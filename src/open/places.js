// Every place of the open story, by its id. One line for each
import { Street } from './street/place.js'; import { Square } from './square/place.js'; import { Under } from './under/place.js';
export const PLACES = Object.fromEntries([Street, Square, Under].map(P => [P.id, P]));
