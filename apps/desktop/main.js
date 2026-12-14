// VazheGo desktop — Electron wrapper around the static site build.
// Loads the bundled _site content so the app is fully offline.
const { app, BrowserWindow, shell, Menu } = require('electron');
const path = require('path');

const SITE = path.join(__dirname, 'site', 'index.html');

function createWindow() {
  const win = new BrowserWindow({
    width: 1280,
    height: 860,
    minWidth: 380,
    minHeight: 560,
    backgroundColor: '#F6F8FA',
    autoHideMenuBar: true,
    title: 'واژه‌گو VazheGo',
    icon: path.join(__dirname, 'icons', 'icon-512.png'),
    webPreferences: {
      preload: path.join(__dirname, 'preload.js'),
      contextIsolation: true,
      nodeIntegration: false,
      spellcheck: false,
    },
  });

  // external links (github, founder site) open in the default browser
  win.webContents.setWindowOpenHandler(({ url }) => {
    if (String(url).startsWith('http')) shell.openExternal(url);
    return { action: 'deny' };
  });

  // the prompter run screen requests fullscreen — allow it
  win.webContents.on('before-input-event', (e, input) => {
    if (input.key === 'F11') {
      win.setFullScreen(!win.isFullScreen());
      e.preventDefault();
    }
  });

  win.loadFile(SITE);
  return win;
}

app.whenReady().then(() => {
  createWindow();
  app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) createWindow();
  });
});

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') app.quit();
});

// minimal persian-aware menu
app.whenReady().then(() => {
  Menu.setApplicationMenu(Menu.buildFromTemplate([
    { role: 'appMenu', label: 'واژه‌گو' },
    { role: 'editMenu' },
    { role: 'viewMenu' },
    { role: 'windowMenu' },
    {
      label: 'راهنما',
      submenu: [{
        label: 'سایت واژه‌گو',
        click: () => shell.openExternal('https://vazhego.github.io'),
      }, {
        label: 'دربارهٔ سازنده',
        click: () => shell.openExternal('https://amirmotefaker.ir'),
      }],
    },
  ]));
});
