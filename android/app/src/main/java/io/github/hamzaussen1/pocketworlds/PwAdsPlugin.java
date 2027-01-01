package io.github.hamzaussen1.pocketworlds;

import android.app.Activity;
import android.os.Handler;
import android.os.Looper;

import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.yandex.mobile.ads.common.AdError;
import com.yandex.mobile.ads.common.AdRequest;
import com.yandex.mobile.ads.common.AdRequestError;
import com.yandex.mobile.ads.common.ImpressionData;
import com.yandex.mobile.ads.common.YandexAds;
import com.yandex.mobile.ads.interstitial.InterstitialAd;
import com.yandex.mobile.ads.interstitial.InterstitialAdEventListener;
import com.yandex.mobile.ads.interstitial.InterstitialAdLoadListener;
import com.yandex.mobile.ads.interstitial.InterstitialAdLoader;
import com.yandex.mobile.ads.rewarded.Reward;
import com.yandex.mobile.ads.rewarded.RewardedAd;
import com.yandex.mobile.ads.rewarded.RewardedAdEventListener;
import com.yandex.mobile.ads.rewarded.RewardedAdLoadListener;
import com.yandex.mobile.ads.rewarded.RewardedAdLoader;

/**
 * Реклама Яндекса (Yandex Mobile Ads) для игры: полноэкранная реклама между забегами и видео за награду.
 * ID рекламных блоков лежат в res/values/ads.xml. Пока там тестовые ID Яндекса: реклама показывается, но денег не приносит.
 * Из игры: Capacitor.nativePromise('PwAds', 'init' | 'showInter' | 'showReward' | 'status', {...}).
 */
@CapacitorPlugin(name = "PwAds")
public class PwAdsPlugin extends Plugin {
    private final Handler main = new Handler(Looper.getMainLooper());
    private boolean started = false;
    private InterstitialAdLoader interLoader;
    private RewardedAdLoader rewardLoader;
    private InterstitialAd inter;
    private RewardedAd reward;
    private boolean interLoading = false, rewardLoading = false;
    private int interFails = 0, rewardFails = 0;

    private String unit(int id) { return getContext().getString(id); }

    @PluginMethod
    public void init(PluginCall call) {
        final boolean consent = call.getBoolean("consent", true);
        main.post(() -> {
            YandexAds.setUserConsent(consent);
            if (!started) {
                started = true;
                YandexAds.initialize(getContext(), () -> main.post(() -> { loadInter(); loadReward(); }));
            }
            call.resolve(state());
        });
    }

    @PluginMethod
    public void status(PluginCall call) { main.post(() -> call.resolve(state())); }

    private JSObject state() {
        JSObject r = new JSObject();
        r.put("inter", inter != null);
        r.put("reward", reward != null);
        return r;
    }

    private void loadInter() {
        if (inter != null || interLoading) return;
        interLoading = true;
        if (interLoader == null) interLoader = new InterstitialAdLoader(getContext());
        interLoader.loadAd(new AdRequest.Builder(unit(R.string.pw_ad_inter)).build(), new InterstitialAdLoadListener() {
            @Override public void onAdLoaded(InterstitialAd ad) { interLoading = false; interFails = 0; inter = ad; }
            @Override public void onAdFailedToLoad(AdRequestError e) {
                interLoading = false; interFails++;
                main.postDelayed(PwAdsPlugin.this::loadInter, retry(interFails));
            }
        });
    }

    private void loadReward() {
        if (reward != null || rewardLoading) return;
        rewardLoading = true;
        if (rewardLoader == null) rewardLoader = new RewardedAdLoader(getContext());
        rewardLoader.loadAd(new AdRequest.Builder(unit(R.string.pw_ad_reward)).build(), new RewardedAdLoadListener() {
            @Override public void onAdLoaded(RewardedAd ad) { rewardLoading = false; rewardFails = 0; reward = ad; }
            @Override public void onAdFailedToLoad(AdRequestError e) {
                rewardLoading = false; rewardFails++;
                main.postDelayed(PwAdsPlugin.this::loadReward, retry(rewardFails));
            }
        });
    }

    /** 15 s, 30 s, 60 s … up to 5 minutes between attempts when there is no ad or no network */
    private long retry(int n) { return Math.min(300_000L, 15_000L << Math.min(n - 1, 5)); }

    @PluginMethod
    public void showInter(PluginCall call) {
        main.post(() -> {
            Activity a = getActivity();
            InterstitialAd ad = inter;
            JSObject r = new JSObject();
            if (ad == null || a == null) { r.put("shown", false); call.resolve(r); loadInter(); return; }
            inter = null;
            final boolean[] done = {false}, shown = {false};
            ad.setAdEventListener(new InterstitialAdEventListener() {
                @Override public void onAdShown() { shown[0] = true; }
                @Override public void onAdFailedToShow(AdError e) { finish(); }
                @Override public void onAdDismissed() { finish(); }
                @Override public void onAdClicked() {}
                @Override public void onAdImpression(ImpressionData d) {}
                private void finish() {
                    if (done[0]) return; done[0] = true;
                    ad.setAdEventListener(null);
                    JSObject o = new JSObject(); o.put("shown", shown[0]); call.resolve(o);
                    loadInter();
                }
            });
            ad.show(a);
        });
    }

    @PluginMethod
    public void showReward(PluginCall call) {
        main.post(() -> {
            Activity a = getActivity();
            RewardedAd ad = reward;
            if (ad == null || a == null) {
                JSObject r = new JSObject(); r.put("shown", false); r.put("rewarded", false); call.resolve(r); loadReward(); return;
            }
            reward = null;
            final boolean[] done = {false}, shown = {false}, got = {false};
            ad.setAdEventListener(new RewardedAdEventListener() {
                @Override public void onAdShown() { shown[0] = true; }
                @Override public void onAdFailedToShow(AdError e) { finish(); }
                @Override public void onAdDismissed() { finish(); }
                @Override public void onAdClicked() {}
                @Override public void onAdImpression(ImpressionData d) {}
                @Override public void onRewarded(Reward rw) { got[0] = true; }
                private void finish() {
                    if (done[0]) return; done[0] = true;
                    ad.setAdEventListener(null);
                    JSObject o = new JSObject(); o.put("shown", shown[0]); o.put("rewarded", got[0]); call.resolve(o);
                    loadReward();
                }
            });
            ad.show(a);
        });
    }
}
