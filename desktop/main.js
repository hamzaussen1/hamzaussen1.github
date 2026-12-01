const { app, BrowserWindow } = require('electron');
const path = require('path');

function createWindow() {
  const win = new BrowserWindow({
    width: 1280,
    height: 800,
    backgroundColor: '#090b1a',
    autoHideMenuBar: true,
    title: 'Карманные миры',
    webPreferences: { contextIsolation: true },
  });
  win.loadFile(path.join(__dirname, 'app', 'index.html'));
  // F11 — полноэкранный режим
  win.webContents.on('before-input-event', (event, input) => {
    if (input.type === 'keyDown' && input.key === 'F11') {
      win.setFullScreen(!win.isFullScreen());
      event.preventDefault();
    }
  });
}

app.whenReady().then(createWindow);
app.on('window-all-closed', () => app.quit());
