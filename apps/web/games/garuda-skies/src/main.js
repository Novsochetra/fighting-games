import { boot, showFault } from './app/boot.js';

try {
  boot(window);
} catch (error) {
  showFault(document, error);
}
