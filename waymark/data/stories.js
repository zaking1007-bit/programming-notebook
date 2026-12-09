(function (root) {
  const stories = [
    {
      id: 'last-echo',
      category: 'Mystery / Detective',
      title: 'The Last Echo',
      logline: 'A missing sound recording can only be reconstructed by following the places that shaped it.',
      premise: 'Archivist June Bell asks your team to help recover the closing minute of a composition that was never finished. The only surviving evidence is a short sequence of written listening notes.',
      backstory: 'In this entirely fictional story, field recordist Ira Vale spent years collecting the sounds of ordinary city life. Before he could finish his final piece, his notebook was separated from its recording. June believes the notes describe a route, not a studio.',
      characters: [
        { name: 'June Bell', role: 'Archivist who wants the work completed, not claimed.' },
        { name: 'Ira Vale', role: 'Fictional field recordist whose notebook starts the mystery.' }
      ],
      objective: 'Reconstruct Ira’s three-part sound map and send June a new ending for the piece.',
      beats: [
        { destinationId: 'center-of-universe', title: 'A voice returns', story: 'June’s first note asks what a sound gives back after it leaves you.', clue: 'A sound leaves this place, then seems to return changed. Name the downtown Tulsa landmark that gives this first note its meaning.', answer: 'center of the universe', hints: ['Think of the place where a sound comes back.', 'The landmark’s name puts it at the center of everything.'], challenge: 'Notice one sound around you and describe how it changes as you listen.' },
        { destinationId: 'guthrie-green', title: 'A shared measure', story: 'The next note is not a solo. Ira wrote that a city keeps time when people gather.', clue: 'Find the Tulsa Arts District green space named for Woody Guthrie. Ira’s second note is about a place made for people to gather.', answer: 'guthrie green', hints: ['The place is named for Woody Guthrie.', 'It is a public green space in the Arts District.'], challenge: 'Choose a safe place to pause and identify one sound made by the shared public space.' },
        { destinationId: 'woody-guthrie-center', title: 'The unfinished line', story: 'June recognizes the final note as a question about who gets to carry a song forward.', clue: 'The last note points to the Tulsa center named for Woody Guthrie. Find the center on Reconciliation Way; do not enter unless you have checked its hours and admission.', answer: 'woody guthrie center', hints: ['It is in the Tulsa Arts District.', 'The center is named for the Oklahoma-born songwriter.'], challenge: 'From a permitted public area, name the cross street at the center’s address.' }
      ],
      finale: 'June records a new coda with your team’s observations. The missing minute is not recovered as an object; it becomes a piece made by people who listened together.',
      researchNote: 'The archivist, recording, and notes are fictional and are not associated with the real cultural institutions on the route.'
    },
    {
      id: 'map-with-no-x',
      category: 'Treasure Hunt',
      title: 'The Map with No X',
      logline: 'A retired mapmaker left a route to a treasure that was never meant to be owned.',
      premise: 'A folded map arrives with its destination missing. Its maker, Celia North, left three instructions: listen before looking, follow what is shared, and leave the place better than you found it.',
      backstory: 'Celia is a fictional cartographer who believed that a map should help people notice one another, not claim territory. She hid no valuables and asks the finder not to dig, climb, or enter restricted property. The “treasure” is a message completed by the group.',
      characters: [
        { name: 'Celia North', role: 'Fictional mapmaker who designed the route as a cooperative puzzle.' },
        { name: 'The Keeper', role: 'An unnamed voice in the map’s notes, revealed to be the team itself.' }
      ],
      objective: 'Solve the map’s three instructions and assemble a sentence that can be shared with the next group.',
      beats: [
        { destinationId: 'center-of-universe', title: 'First fold: listen', story: 'The map begins with a circle and a reminder that not every landmark needs to be touched.', clue: 'Begin at the downtown Tulsa landmark whose name suggests a center and whose reputation invites careful listening.', answer: 'center of the universe', hints: ['The first instruction is about listening.', 'Look for the landmark known as the Center of the Universe.'], challenge: 'Record a word for a sound you can hear from a safe, permitted spot.' },
        { destinationId: 'guthrie-green', title: 'Second fold: share', story: 'The map’s margin says the next marker is a place people use together, not a secret hiding place.', clue: 'Find the Arts District gathering place named for Woody Guthrie. The map’s second instruction is to share.', answer: 'guthrie green', hints: ['It is a green space in downtown Tulsa.', 'Its name is Guthrie Green.'], challenge: 'As a team, choose one word that describes a welcoming public place.' },
        { destinationId: 'blue-dome-district', title: 'Final fold: give back', story: 'The last fold is blank. Celia left room for the team to write the destination in its own words.', clue: 'The map points toward Tulsa’s Blue Dome District. Treat this as a route-planning placeholder until a specific, permitted public stop is verified.', answer: 'blue dome district', hints: ['It is a Tulsa district, not a buried cache.', 'The district’s name describes a blue dome.'], challenge: 'Complete Celia’s sentence: “A city’s best treasure is ____.”' }
      ],
      finale: 'The group writes its sentence on a take-home card. There is no physical cache to search for; the treasure is a useful message another team can carry.',
      researchNote: 'The mapmaker and treasure are fictional. The Blue Dome stop is unverified and must be replaced with a specific approved public destination before play.'
    },
    {
      id: 'blueprint-margins',
      category: 'Historical Adventure',
      title: 'Blueprints in the Margins',
      logline: 'A present-day researcher follows a fictional apprentice’s notebook to learn how a city remembers its buildings.',
      premise: 'Researcher Lena Ortiz finds a set of unsigned sketches in a family archive. They are not presented as an authentic historical document; they are prompts for a group to compare verified public sources with what can be seen from the sidewalk.',
      backstory: 'In this fictional story, apprentice Ada Mercer kept notes about proportion, materials, and the people who use a building. Lena wants to publish a small walking guide, but only if every historical claim can be checked against a reliable source.',
      characters: [
        { name: 'Lena Ortiz', role: 'Fictional researcher who refuses to publish an unchecked claim.' },
        { name: 'Ada Mercer', role: 'Fictional apprentice whose notebook frames the route.' }
      ],
      objective: 'Match three architectural observations to sourced historical notes, then write a short, evidence-based caption for the route.',
      beats: [
        { destinationId: 'art-deco-district', title: 'A shape, not a date', story: 'Ada begins with a silhouette and asks the reader to describe before interpreting.', clue: 'Start in Tulsa’s Art Deco district. This is a suggested area only; choose a specific public-facing building after verifying its identity and access.', answer: 'art deco district', hints: ['The route begins with architecture, not a person.', 'The suggested area is the Art Deco district.'], challenge: 'Describe a visible shape without guessing its age or architect.' },
        { destinationId: 'center-of-universe', title: 'A city in layers', story: 'The second page asks how a familiar place can gain new meanings over time.', clue: 'The next notebook prompt points to the downtown Center of the Universe. Use a verified source for any historical detail you add.', answer: 'center of the universe', hints: ['Look for the named downtown landmark.', 'The clue answer is Center of the Universe.'], challenge: 'Separate one direct observation from one question that needs research.' },
        { destinationId: 'guthrie-green', title: 'The caption we can defend', story: 'Lena’s final note is a test: can the team write something accurate without pretending to know more than it does?', clue: 'Finish at Guthrie Green. The last page asks for a caption about a shared public place, supported by verified information.', answer: 'guthrie green', hints: ['It is a downtown Tulsa green space.', 'The answer is Guthrie Green.'], challenge: 'Write a two-sentence caption: one observation, one fact with a cited source.' }
      ],
      finale: 'Lena publishes the caption with its source attached and leaves the uncertain details out. The team’s final discovery is that responsible history includes saying what is not yet known.',
      researchNote: 'Ada Mercer and her notebook are fictional. Historical facts, building identifications, and route access must be independently sourced before publication.'
    },
    {
      id: 'quiet-grid',
      category: 'Urban Exploration',
      title: 'The Quiet Grid',
      logline: 'A street artist’s fictional field guide turns overlooked public details into a portrait of a neighborhood.',
      premise: 'Illustrator Noor Haddad is preparing a fold-out guide called The Quiet Grid. She asks your team to collect three kinds of observation—pattern, pause, and connection—using only permitted public places.',
      backstory: 'Noor believes urban exploration is attention, not trespass. Her guide contains no hidden objects or private addresses. Each stop asks the team to notice a detail, discuss what it might mean, and leave the site unchanged.',
      characters: [
        { name: 'Noor Haddad', role: 'Fictional illustrator who makes guides from careful observation.' },
        { name: 'The Field Team', role: 'Participants whose notes complete the final page.' }
      ],
      objective: 'Collect three observation notes and turn them into a respectful, accessible mini-guide to the route.',
      beats: [
        { destinationId: 'blue-dome-district', title: 'Pattern', story: 'Noor’s first prompt asks the team to find repetition in a public view, without entering a business or crossing a barrier.', clue: 'Begin in the Blue Dome District. Choose a specific permitted public viewpoint before using this placeholder in a real hunt.', answer: 'blue dome district', hints: ['The first note is about repetition.', 'The suggested district is Blue Dome.'], challenge: 'Describe a visible repeating pattern from a public path.' },
        { destinationId: 'guthrie-green', title: 'Pause', story: 'The second prompt is deliberately quiet: a useful guide leaves room for people to rest.', clue: 'Find Guthrie Green, the Arts District green space. Noor’s second word is pause.', answer: 'guthrie green', hints: ['The stop is a shared green space.', 'Look for Guthrie Green.'], challenge: 'Identify a place to pause without blocking a path or disturbing an event.' },
        { destinationId: 'gathering-place', title: 'Connection', story: 'Noor’s final page is about how a route connects people, not how quickly it can be crossed.', clue: 'The suggested final location is Gathering Place. Verify its current hours, access rules, and route before selecting it.', answer: 'gathering place', hints: ['It is a Tulsa park named for bringing people together.', 'The suggested destination is Gathering Place.'], challenge: 'Name one way the route could be made easier to follow or more accessible.' }
      ],
      finale: 'The group assembles its pattern, pause, and connection notes into a short guide. Noor’s last instruction is to share observations without disturbing the places that made them possible.',
      researchNote: 'Noor and the field guide are fictional. Suggested locations and accessible routes require verification; never enter private or restricted areas.'
    }
  ];

  root.WAYMARK_STORIES = stories;
  if (typeof module !== 'undefined' && module.exports) module.exports = stories;
})(globalThis);
