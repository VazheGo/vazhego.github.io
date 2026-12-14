// preload: exposes a tiny bridge so the site can detect desktop mode if needed
const { contextBridge } = require('electron');
contextBridge.exposeInMainWorld('vazhegoDesktop', {
  platform: process.platform,
  version: process.versions.electron,
});
