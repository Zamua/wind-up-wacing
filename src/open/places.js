// Every place of the open story, by its id. One line for each
import { Street } from './street/place.js'; import { Park } from './park/place.js'; import { Square } from './square/place.js'; import { Under } from './under/place.js'; import { Site } from './site/place.js'; import { Farm } from './farm/place.js'; import { Night } from './night/place.js';
export const PLACES = Object.fromEntries([Street, Park, Square, Under, Site, Farm, Night].map(P => [P.id, P]));
