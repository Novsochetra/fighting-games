import { installKeys } from '../../../../../packages/map-editor/src/ui/keys.js';
import { installMarks } from '../../../../../packages/map-editor/src/ui/marks.js';
import { mountEditor } from '../../../../../packages/map-editor/src/mount-editor.js';
import { MAP_KIT } from './map-kit.js';
import { MAPS } from './maps.js';

const editor = mountEditor(document.getElementById('editor'), {
  window,
  kit: MAP_KIT,
  game: 'steel-and-dust',
  maps: MAPS,
  storage: window.localStorage,
});
installKeys(window, editor);
installMarks(window, editor);
