// The places that are built, and the car that first place wins there: every place has its own. A new one gets a line here (and its picture img/room_<id>.webp); src/tours.js knows where on the map it belongs.
export const ROOMS = {
  living: { name: 'Living room', prize: 'biscuit', laps: 3 }, kitchen: { name: 'Kitchen', prize: 'sundae', laps: 3 }, bathroom: { name: 'Bathroom', prize: 'tubby', laps: 3 }, bedroom: { name: 'Bedroom', prize: 'zip', laps: 3 },
  bowling: { name: 'Bowling alley', prize: 'kingpin', laps: 3 },
  laundromat: { name: 'Laundromat', prize: 'tumble', laps: 4 },
  theater: { name: 'Movie theater', prize: 'kernel', laps: 3 },
  arcade: { name: 'Pizza arcade', prize: 'nickel', laps: 3 },
  yard: { name: 'Backyard', prize: 'picnic', laps: 3 },
  attic: { name: 'Attic', prize: 'crackle', laps: 3 },
  garage: { name: 'Garage', prize: 'dozer', laps: 3 },
  toystore: { name: 'Toy store', prize: 'brick', laps: 3 },
  museum: { name: 'Museum at night', prize: 'fossil', laps: 3 },
  airport: { name: 'Airport', prize: 'layover', laps: 3 },
  street: { name: 'Over the Street', prize: 'comet', laps: 3 },
  longway: { name: 'The Long Way Home', prize: 'midnight', laps: 1 },
  train: { name: 'Night train', prize: 'sleeper', laps: 3 },
  cabin: { name: 'Ski cabin', prize: 'flurry', laps: 3 },
  beach: { name: 'Beach', prize: 'bucket', laps: 3 },
  ship: { name: 'Cruise ship', prize: 'ahoy', laps: 3 } };
