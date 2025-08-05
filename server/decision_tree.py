class Node:
    def __init__(self, question=None, yes=None, no=None, guess=None):
        self.question = question
        self.yes = yes
        self.no = no
        self.guess = guess  # Only for leaf nodes

    def is_leaf(self):
        return self.guess is not None

def build_tree():
    return Node(
        question="Is it a living thing?",
        yes=Node(
            question="Is it a human?",
            yes=Node(
                question="Is the person real?",
                yes=Node(
                    question="Are they alive today?",
                    yes = Node(
                        question = "Are they an entrepreneur?",
                        yes = Node(
                            question = "Are they associated with space travel?",
                            yes = Node(
                                question = "Are they the founder of SpaceX?",
                                yes = Node(guess = "It's Elon Musk!"),
                                no = Node(guess = "It's Jeff Bezos!")  # Founder of Blue Origin
                            ),
                            no = Node(
                                question = "Are they known for software development?",
                                yes = Node(
                                    question = "Did they co-found Microsoft?",
                                    yes = Node(guess = "It's Bill Gates!"),
                                    no = Node(guess = "It's Mark Zuckerberg!")  # Facebook
                                ),
                                no = Node(
                                    question = "Are they famous in India?",
                                    yes = Node(
                                        question = "Are they an industrialist?",
                                        yes = Node(guess = "It's Ratan Tata!"),
                                        no = Node(
                                            question = "Are they involved in startups or e-commerce?",
                                            yes = Node(guess = "It's Byju Raveendran!"),  # BYJU's founder
                                            no = Node(
                                                question = "Are they a spiritual or motivational leader?",
                                                yes = Node(guess = "It's Sadhguru!"),
                                                no = Node(guess = "It's Nandan Nilekani!")  # Infosys & Aadhaar
                                            )
                                        )
                                    ),
                                    no = Node(
                                        question = "Are they associated with Apple?",
                                        yes = Node(guess = "It's Steve Jobs!"),
                                        no = Node(
                                            question = "Are they the founder of Facebook?",
                                            yes = Node(guess = "It's Mark Zuckerberg!"),
                                            no = Node(
                                                question = "Are they the founder of Amazon?",
                                                yes = Node(guess = "It's Jeff Bezos!"),
                                                no = Node(guess = "It's Elon Musk!")
                                            )
                                        )
                                    ) 
                                )
                            )
                        ),
                        no = Node(
                            question = "Are they a famous sports personality?",
                                yes = Node(
                                    question = "Do they play football (soccer)?",
                                    yes = Node(
                                        question = "Are they Portuguese?",
                                        yes = Node(guess = "It's Cristiano Ronaldo!"),
                                        no = Node(
                                            question = "Are they Indian?",
                                            yes = Node(
                                                question = "Are they still playing?",
                                                    yes = Node(guess = "It's Sunil Chhetri!"),
                                                    no = Node(guess = "It's Bhaichung Bhutia!")
                                                    ),
                                            no = Node(
                                                question = "Are they French?",
                                                    yes = Node(
                                                        question = "Are they a forward?",
                                                        yes = Node(guess = "It's Kylian Mbappé!"),
                                                        no = Node(guess = "It's N'Golo Kanté!")
                                                    ),
                                                    no = Node(
                                                        question = "Are they Norwegian?",
                                                        yes = Node(guess = "It's Erling Haaland!"),
                                                        no = Node(guess = "It's Mohamed Salah!")
                                                    )
                                            )
                                        )
                                    ),
                                    no = Node(
                                        question = "Are they a cricketer?",
                                        yes = Node(
                                            question = "Are they Indian?",
                                            yes = Node(
                                                question = "Are they a batsman?",
                                                yes = Node(
                                                    question = "Are they currently active?",
                                                    yes = Node(guess = "It's Virat Kohli!"),
                                                    no = Node(guess = "It's Sachin Tendulkar!")
                                                ),
                                                no = Node(
                                                    question = "Are they a fast bowler?",
                                                    yes = Node(guess = "It's Jasprit Bumrah!"),
                                                    no = Node(guess = "It's Ravichandran Ashwin!")
                                                )
                                            ),
                                            no = Node(
                                                question = "Are they from South Africa?",
                                                yes = Node(
                                                    question = "Are they a batsman?",
                                                    yes = Node(guess = "It's AB de Villiers!"),
                                                    no = Node(guess = "It's Kagiso Rabada!")
                                                ),
                                                no = Node(
                                                    question = "Are they from Australia?",
                                                    yes = Node(
                                                        question = "Are they a batsman?",
                                                        yes = Node(guess = "It's Steve Smith!"),
                                                        no = Node(guess = "It's Pat Cummins!")
                                                    ),
                                                    no = Node(guess = "It's Joe Root!")  # England
                                                )
                                            )

                                        ),
                                        no = Node(
                                            question = "Are they a tennis player?",
                                            yes = Node(guess = "It's Serena Williams!"),
                                            no = Node(guess = "It's Michael Jordan!")  # Basketball
                                        )
                                    )
                                ),
                                no = Node(
                                    question = "Are they a singer?",
                                    yes = Node(
                                        question = "Are they American?",
                                        yes = Node(guess = "It's Taylor Swift!"),
                                        no = Node(guess = "It's BTS!")  # Korean pop band
                                    ),
                                    no = Node(
                                        question = "Are they an actor?",
                                        yes = Node(guess = "It's Shah Rukh Khan!"),
                                        no = Node(guess = "It's MrBeast!")  # Internet celebrity
                                    )
                                )

                        )
                    ),
                        no = Node(
                            question = "Are they a scientist?",
                            yes = Node(guess = "It's Albert Einstein!"),
                            no = Node(guess = "It's Sherlock Holmes!")
            )
                ),
                no=Node(
                    question="Is the character from a movie?",
                    yes=Node(
                        guess="It's Harry Potter!"),
                    no=Node(
                        guess="It's Sherlock Holmes!")
                )
            ),
            no=Node(
                question="Is it an animal?",
                yes=Node(
                    question="Can it fly?",
                    yes=Node(
                        question="Is it a real animal?",
                        yes=Node(
                            question="Is it a bird?",
                            yes=Node(
                                question="Is it a pet?",
                                yes=Node(guess="It's a parrot!"),
                                no=Node(
                                    question="Is it a bird of prey?",
                                    yes=Node(guess="It's an eagle!"),
                                    no=Node(guess="It's a pigeon!")
                                )
                            ),
                            no=Node(
                                question="Is it a flying mammal?",
                                yes=Node(guess="It's a bat!"),
                                no=Node(guess="It's a flying insect like a butterfly!")
                            )
                        ),
                        no=Node(
                            question="Is it mythical?",
                            yes=Node(
                                question="Is it a dragon?",
                                yes=Node(guess="It's a dragon!"),
                                no=Node(guess="It's a phoenix!")
                            ),
                            no=Node(guess="It's an extinct flying creature like a pterosaur!")
                        )
                    ),
                    no=Node(
                        question="Does it live underwater?",
                        yes=Node(
                            question="Is it real?",
                            yes=Node(
                                question="Is it a mammal?",
                                yes=Node(guess="It's a dolphin!"),
                                no=Node(
                                    question="Is it a fish?",
                                    yes=Node(guess="It's a shark!"),
                                    no=Node(guess="It's an octopus!")
                                )
                            ),
                            no=Node(
                                question="Is it mythical?",
                                yes=Node(
                                    question="Is it a sea serpent?",
                                    yes=Node(guess="It's the Kraken!"),
                                    no=Node(guess="It's a mermaid!")
                                ),
                                no=Node(guess="It's a megalodon!")  # Extinct
                            )
                        ),
                        no=Node(
                            question="Does it walk on land?",
                            yes=Node(
                                question="Is it a mammal?",
                                yes=Node(
                                    question="Is it a pet?",
                                    yes=Node(guess="It's a dog!"),
                                    no=Node(
                                        question="Is it a wild animal?",
                                        yes=Node(
                                            question="Is it a big cat?",
                                            yes=Node(guess="It's a tiger!"),
                                            no=Node(guess="It's an elephant!")
                                        ),
                                        no=Node(guess="It's a cow!")
                                    )
                                ),
                                no=Node(
                                    question="Is it a reptile?",
                                    yes=Node(guess="It's a crocodile!"),
                                    no=Node(guess="It's a frog!")  # Amphibian
                                )
                            ),
                            no=Node(
                                question="Is it extinct?",
                                yes=Node(
                                    question="Was it a dinosaur?",
                                    yes=Node(guess="It's a Tyrannosaurus Rex!"),
                                    no=Node(guess="It's a woolly mammoth!")
                                ),
                                no=Node(
                                    question="Is it mythical?",
                                    yes=Node(
                                        question="Is it a unicorn?",
                                        yes=Node(guess="It's a unicorn!"),
                                        no=Node(guess="It's a centaur!")
                                    ),
                                    no=Node(guess="It's a slug!")  # Land animal, non-mythical
                                )
                            )
                        )
                    )
                ),
                no=Node(
                    question="Is it a plant?",
                    yes=Node(
                        question="Is it a flowering plant?",
                        yes=Node(
                            question="Is it commonly cultivated?",
                            yes=Node(
                                question="Is it ornamental or decorative?",
                                yes=Node(
                                    question="Is it known for fragrance?",
                                    yes=Node(guess="It's a rose!"),
                                    no=Node(guess="It's a tulip!")
                                ),
                                no=Node(
                                    question="Is it grown for food?",
                                    yes=Node(
                                        question="Is it a fruit-bearing plant?",
                                        yes=Node(guess="It's a tomato plant!"),
                                        no=Node(guess="It's a lettuce!")
                                    ),
                                    no=Node(guess="It's a cotton plant!")  # Industrial use
                                )
                            ),
                            no=Node(
                                question="Is it a wild flowering plant?",
                                yes=Node(guess="It's a dandelion!"),
                                no=Node(guess="It's a Himalayan Blue Poppy!")
                            )
                        ),
                        no=Node(
                            question="Is it an aquatic plant?",
                            yes=Node(
                                question="Does it float on water?",
                                yes=Node(guess="It's a water lily!"),
                                no=Node(guess="It's an eelgrass!")
                            ),
                            no=Node(
                                question="Is it a medicinal or herb plant?",
                                yes=Node(
                                    question="Is it used in Ayurveda?",
                                    yes=Node(guess="It's tulsi!"),
                                    no=Node(guess="It's ginseng!")
                                ),
                                no=Node(
                                    question="Is it a tree or shrub?",
                                    yes=Node(
                                        question="Is it a coniferous tree?",
                                        yes=Node(guess="It's a pine tree!"),
                                        no=Node(
                                            question="Is it a deciduous tree?",
                                            yes=Node(guess="It's an oak tree!"),
                                            no=Node(guess="It's a baobab tree!")  # Unusual form
                                        )
                                    ),
                                    no=Node(
                                        question="Is it a non-vascular plant?",
                                        yes=Node(guess="It's moss!"),
                                        no=Node(guess="It's a fern!")  # Vascular, non-flowering
                                    )
                                )
                            )
                        )
                    ),
                    no=Node(guess="It's not a plant.")
)

            )

        ),
        no=Node(
            question="Is it man-made?",
            yes=Node(
                question="Is it electronic?",
                yes=Node(
                    question="Is it used for communication?",
                    yes=Node(
                        question="Is it handheld?",
                        yes=Node(
                            question="Can it make phone calls?",
                            yes=Node(guess="It's a smartphone!"),
                            no=Node(guess="It's a walkie-talkie!")
                        ),
                        no=Node(
                            question="Is it used for broadcasting?",
                            yes=Node(guess="It's a television!"),
                            no=Node(guess="It's a desktop computer!")
                        )
                    ),
                    no=Node(
                        question="Is it used for gaming?",
                        yes=Node(
                            question="Is it portable?",
                            yes=Node(guess="It's a Nintendo Switch!"),
                            no=Node(
                                question="Is it from Sony?",
                                yes=Node(guess="It's a PlayStation!"),
                                no=Node(guess="It's an Xbox!")
                            )
                        ),
                        no=Node(
                            question="Is it used in the kitchen?",
                            yes=Node(
                                question="Does it heat food?",
                                yes=Node(guess="It's a microwave oven!"),
                                no=Node(guess="It's a blender!")
                            ),
                            no=Node(
                                question="Is it used for cleaning?",
                                yes=Node(guess="It's a vacuum cleaner!"),
                                no=Node(guess="It's a calculator!")
                            )
                        )
                    )
                ),
                no=Node(
                    question="Is it a vehicle?",
                    yes=Node(
                        question="Does it run on land?",
                        yes=Node(
                            question="Is it a two-wheeler?",
                            yes=Node(guess="It's a motorcycle!"),
                            no=Node(
                                question="Is it used for transporting goods?",
                                yes=Node(guess="It's a truck!"),
                                no=Node(guess="It's a car!")
                            )
                        ),
                        no=Node(
                            question="Does it fly?",
                            yes=Node(guess="It's an airplane!"),
                            no=Node(guess="It's a boat!")
                        )
                    ),
                    no=Node(
                        question="Is it a tool?",
                        yes=Node(
                            question="Is it powered?",
                            yes=Node(guess="It's a power drill!"),
                            no=Node(
                                question="Is it used for hitting?",
                                yes=Node(guess="It's a hammer!"),
                                no=Node(guess="It's a screwdriver!")
                            )
                        ),
                        no=Node(
                            question="Is it furniture?",
                            yes=Node(
                                question="Is it for sitting?",
                                yes=Node(guess="It's a chair!"),
                                no=Node(guess="It's a table!")
                            ),
                            no=Node(
                                question="Is it wearable?",
                                yes=Node(
                                    question="Is it worn on the head?",
                                    yes=Node(guess="It's a cap!"),
                                    no=Node(guess="It's a jacket!")
                                ),
                                no=Node(guess="It's a book!")
                            )
                        )
                    )
                )
            ),

            no=Node(
                question="Is it a place?",
                yes=Node(
                    question="Is it a country?",
                    yes=Node(
                        question="Is it in Europe?",
                        yes=Node(
                            question="Is it known for pizza?",
                            yes=Node(guess="It's Italy!"),
                            no=Node(guess="It's France!")
                        ),
                        no=Node(
                            question="Is it in Asia?",
                            yes=Node(
                                question="Is it known for the Taj Mahal?",
                                yes=Node(guess="It's India!"),
                                no=Node(guess="It's Japan!")
                            ),
                            no=Node(
                                question="Is it in Africa?",
                                yes=Node(guess="It's Egypt!"),
                                no=Node(guess="It's the United States!")
                            )
                        )
                    ),
                    no=Node(
                        question="Is it a city?",
                        yes=Node(
                            question="Is it in the USA?",
                            yes=Node(
                                question="Is it known for Hollywood?",
                                yes=Node(guess="It's Los Angeles!"),
                                no=Node(guess="It's New York City!")
                            ),
                            no=Node(
                                question="Is it in Europe?",
                                yes=Node(guess="It's London!"),
                                no=Node(guess="It's Tokyo!")
                            )
                        ),
                        no=Node(
                            question="Is it a natural location?",
                            yes=Node(
                                question="Is it a canyon?",
                                yes=Node(guess="It's the Grand Canyon!"),
                                no=Node(
                                    question="Is it a mountain?",
                                    yes=Node(guess="It's Mount Everest!"),
                                    no=Node(guess="It's the Amazon Rainforest!")
                                )
                            ),
                            no=Node(
                                question="Is it a man-made structure?",
                                yes=Node(
                                    question="Is it a historical monument?",
                                    yes=Node(guess="It's the Eiffel Tower!"),
                                    no=Node(guess="It's the Burj Khalifa!")
                                ),
                                no=Node(guess="It's Disneyland!")
                            )
                        )
                    )
                ),
                no=Node(
                    question="Is it something in the sky?",
                    yes=Node(
                        question="Is it weather-related?",
                        yes=Node(guess="It's a cloud!"),
                        no=Node(guess="It's a star!")
                    ),
                    no=Node(guess="It's an idea or concept!")
                )
            )
        )
    )
