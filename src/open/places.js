// Every place of the open story, by its id. One line for each
import { Street } from './street/place.js';
export const PLACES = Object.fromEntries([Street].map(P => [P.id, P]));
