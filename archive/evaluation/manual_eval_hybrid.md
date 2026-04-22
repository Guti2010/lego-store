# LEGO Recommender Manual Evaluation (hybrid)

Top K: 10

Use `manual_relevance` in the CSV with a compact scale such as 0=irrelevant, 1=partial, 2=relevant.

## q01 - quiero un technic grande para adulto

- Language: es
- Expected intent: Technic, adulto, muchas piezas
- Detected filters: `{"age_group_label": "adult", "min_pieces": 500, "theme": "Technic"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Bugatti Chiron | Technic | 349.99 | 16.0 | 3599 | 0.4298 | Se alinea con el tema o subtema pedido. |
| 2 | BMW M 1000 RR | Technic | 249.99 | 18.0 | 1920 | 0.4225 | Se alinea con el tema o subtema pedido. |
| 3 | Cat D11 Bulldozer | Technic | 499.99 | 18.0 | 3854 | 0.4138 | Se alinea con el tema o subtema pedido. |
| 4 | Ford F-150 Raptor | Technic | 99.99 | 18.0 | 1379 | 0.4101 | Se alinea con el tema o subtema pedido. |
| 5 | Porsche 911 GT3 RS | Technic | 299.99 | 16.0 | 2704 | 0.4078 | Se alinea con el tema o subtema pedido. |
| 6 | Lamborghini Sián FKP 37 | Technic | 449.99 | 18.0 | 3696 | 0.4077 | Se alinea con el tema o subtema pedido. |
| 7 | Ferrari 488 GTE 'AF Corse #51' | Technic | 199.99 | 18.0 | 1677 | 0.3981 | Se alinea con el tema o subtema pedido. |
| 8 | Ferrari Daytona SP3 | Technic | 449.99 | 18.0 | 3778 | 0.3914 | Se alinea con el tema o subtema pedido. |
| 9 | McLaren Formula 1 Race Car | Technic | 199.99 | 18.0 | 1432 | 0.3673 | Se alinea con el tema o subtema pedido. |

## q02 - algo barato de star wars

- Language: es
- Expected intent: Star Wars economico
- Detected filters: `{"max_us_retail_price": 50.0, "theme": "Star Wars"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Star Wars Advent Calendar | Star Wars | 39.99 |  | 280 | 0.5879 | Coincide con terminos del nombre. |
| 2 | AT-RT | Star Wars | 19.99 | 7.0 | 222 | 0.5715 | Se alinea con el tema o subtema pedido. |
| 3 | Death Star Cannon | Star Wars | 19.99 | 7.0 | 159 | 0.4936 | Coincide con terminos del nombre. |
| 4 | AT-ST | Star Wars | 19.99 |  | 244 | 0.4911 | Se alinea con el tema o subtema pedido. |
| 5 | Rey | Star Wars | 24.99 | 8.0 | 85 | 0.4786 | Se alinea con el tema o subtema pedido. |
| 6 | AAT | Star Wars | 24.99 | 7.0 | 251 | 0.4772 | Se alinea con el tema o subtema pedido. |
| 7 | StarScavenger | Star Wars | 49.99 | 8.0 | 558 | 0.4706 | Se alinea con el tema o subtema pedido. |
| 8 | Star Wars Advent Calendar | Star Wars | 39.99 |  | 335 | 0.5866 | Coincide con terminos del nombre. |
| 9 | Sandspeeder | Star Wars | 29.99 | 7.0 | 278 | 0.466 | Se alinea con el tema o subtema pedido. |
| 10 | Slave I | Star Wars | 49.99 | 8.0 | 537 | 0.4593 | Se alinea con el tema o subtema pedido. |

## q03 - un set para nino pequeno

- Language: es
- Expected intent: Set infantil o para edad baja
- Detected filters: `{"age_group_label": "child", "max_agerange_min": 6}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Fire Starter Set | City | 9.99 | 5.0 | 90 | 0.5664 | Coincide con terminos del nombre. |
| 2 | Starter Set | Ninjago | 19.99 | 6.0 | 62 | 0.5629 | Coincide con terminos del nombre. |
| 3 | Starter Set 300 | Basic | 0.0 | 3.0 | 253 | 0.5579 | Coincide con terminos del nombre. |
| 4 | Space Starter Set | City | 9.99 | 5.0 | 107 | 0.5517 | Coincide con terminos del nombre. |
| 5 | Toddler Starter Building Set | Duplo | 19.99 | 1.0 | 37 | 0.4715 | Coincide con terminos del nombre. |
| 6 | LEGO City Starter Set | City | 29.99 | 5.0 | 242 | 0.5337 | Coincide con terminos del nombre. |
| 7 | LEGO City Starter Set | City | 29.99 | 5.0 | 272 | 0.5271 | Coincide con terminos del nombre. |
| 8 | My First LEGO Set | Bricks and More | 14.99 | 4.0 | 231 | 0.3158 | Coincide con terminos del nombre. |
| 9 | Spinjitzu Starter Set | Ninjago | 19.99 | 6.0 | 57 | 0.4765 | Coincide con terminos del nombre. |
| 10 | Basic Brick Set | Classic | 19.99 | 4.0 | 300 | 0.2975 | Coincide con terminos del nombre. |

## q04 - algo de carros

- Language: es
- Expected intent: Vehiculos o autos
- Detected filters: `{}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Grem | Cars | 0.0 | 6.0 | 52 | 0.5188 | Se alinea con el tema o subtema pedido. |
| 2 | Racing Cars | City | 29.99 | 5.0 | 190 | 0.4569 | Coincide con terminos del nombre. |
| 3 | Cool Cars | Creator | 12.99 |  | 206 | 0.45 | Coincide con terminos del nombre. |
| 4 | Race Cars | Duplo | 49.99 | 2.0 | 44 | 0.4249 | Coincide con terminos del nombre. |
| 5 | Cars | Miscellaneous | 0.0 | 10.0 | 407 | 0.4243 | Coincide con terminos del nombre. |
| 6 | Cars Building Set | Bricks and More | 9.99 | 4.0 | 139 | 0.42 | Coincide con terminos del nombre. |
| 7 | Train Cars | Trains | 0.0 |  | 378 | 0.4032 | Coincide con terminos del nombre. |
| 8 | Race Cars | Books | 0.0 | 7.0 | 124 | 0.3936 | Coincide con terminos del nombre. |
| 9 | Battle Cars | Technic | 0.0 |  | 115 | 0.3698 | Coincide con terminos del nombre. |
| 10 | Creative Cars | Duplo | 19.99 | 1.0 | 40 | 0.4169 | Coincide con terminos del nombre. |

## q05 - quiero una nave espacial

- Language: es
- Expected intent: Nave, espacio o Star Wars
- Detected filters: `{}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Benny's Spaceship, Spaceship, SPACESHIP! | The LEGO Movie | 99.99 | 9.0 | 940 | 0.5455 | Alta similitud textual en campos principales del catalogo. |
| 2 | XL-15 Spaceship | Disney | 49.99 | 8.0 | 497 | 0.4689 | Coincide con terminos del nombre. |
| 3 | Space Speeder | Space | 3.49 | 5.0 | 14 | 0.4661 | Coincide con terminos del nombre. |
| 4 | Space Transport | Space | 0.0 |  | 86 | 0.4575 | Coincide con terminos del nombre. |
| 5 | Space Jet | Town | 0.0 | 6.0 | 23 | 0.3855 | Coincide con terminos del nombre. |
| 6 | Space Jet | Space | 0.0 |  | 23 | 0.4407 | Coincide con terminos del nombre. |
| 7 | Space Plane | Space | 0.0 |  | 19 | 0.4364 | Coincide con terminos del nombre. |
| 8 | Space Explorers | Space | 0.0 |  | 39 | 0.4307 | Coincide con terminos del nombre. |
| 9 | Space Swarmer | Space | 11.99 | 7.0 | 86 | 0.4194 | Coincide con terminos del nombre. |
| 10 | Space Police Car | Space | 0.0 |  | 23 | 0.4175 | Coincide con terminos del nombre. |

## q06 - quiero algo dificil para construir

- Language: es
- Expected intent: Set avanzado, experto o muchas piezas
- Detected filters: `{"difficulty": "advanced", "min_pieces": 500}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Shuttle Adventure | Advanced models | 99.99 | 16.0 | 1204 | 0.4075 | Se alinea con el tema o subtema pedido. |
| 2 | Vader's TIE Advanced | Star Wars | 99.99 | 14.0 | 1212 | 0.3641 | Coincide con terminos del nombre. |
| 3 | Holiday Train | Advanced models | 89.99 |  | 965 | 0.4052 | Se alinea con el tema o subtema pedido. |
| 4 | Sceneries Set | Education | 0.0 |  | 1207 | 0.2991 | Coincide con terminos del nombre. |
| 5 | Basic Set #8 | Universal Building Set | 0.0 |  | 776 | 0.2945 | Coincide con terminos del nombre. |
| 6 | Medium LEGO DACTA Basic Set | Dacta | 0.0 |  | 822 | 0.2799 | Coincide con terminos del nombre. |
| 7 | Creator Box Set | Creator | 0.0 |  | 500 | 0.2785 | Coincide con terminos del nombre. |
| 8 | Farm Set | Building Set with People | 0.0 |  | 526 | 0.2736 | Coincide con terminos del nombre. |
| 9 | Basic Building Set | Basic | 0.0 |  | 635 | 0.2723 | Coincide con terminos del nombre. |
| 10 | 857 Piece Basic Set | Samsonite | 0.0 |  | 857 | 0.2661 | Coincide con terminos del nombre. |

## q07 - lego architecture para adulto

- Language: es
- Expected intent: Architecture adulto
- Detected filters: `{"age_group_label": "adult", "theme": "Architecture"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Studio | Architecture | 159.99 | 16.0 | 1210 | 0.5239 | Se alinea con el tema o subtema pedido. |
| 2 | Dubai | Architecture | 59.99 | 16.0 | 740 | 0.4984 | Se alinea con el tema o subtema pedido. |
| 3 | Robie House | Architecture | 199.99 | 16.0 | 2276 | 0.4872 | Se alinea con el tema o subtema pedido. |
| 4 | The White House | Architecture | 99.99 | 18.0 | 1483 | 0.4503 | Se alinea con el tema o subtema pedido. |
| 5 | Fallingwater | Architecture | 99.99 | 16.0 | 811 | 0.4619 | Se alinea con el tema o subtema pedido. |
| 6 | Tokyo | Architecture | 59.99 | 16.0 | 547 | 0.45 | Se alinea con el tema o subtema pedido. |
| 7 | The Great Pyramid of Giza | Architecture | 129.99 | 18.0 | 1476 | 0.4092 | Se alinea con el tema o subtema pedido. |
| 8 | Singapore | Architecture | 59.99 | 18.0 | 827 | 0.4436 | Se alinea con el tema o subtema pedido. |
| 9 | Empire State Building | Architecture | 129.99 | 16.0 | 1767 | 0.3865 | Se alinea con el tema o subtema pedido. |
| 10 | Taj Mahal | Architecture | 119.99 | 18.0 | 2022 | 0.3861 | Se alinea con el tema o subtema pedido. |

## q08 - castillo grande con muchas piezas

- Language: es
- Expected intent: Castillos grandes o detallados
- Detected filters: `{"min_pieces": 500}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Medieval Castle | Creator | 99.99 | 9.0 | 1426 | 0.3335 | Alta similitud textual en campos principales del catalogo. |
| 2 | Lion Knights' Castle | Icons | 399.99 | 18.0 | 4514 | 0.3328 | Alta similitud textual en campos principales del catalogo. |
| 3 | Royal Knight's Castle | Castle | 0.0 |  | 764 | 0.3267 | Alta similitud textual en campos principales del catalogo. |
| 4 | Knighton Castle | Nexo Knights | 129.99 | 9.0 | 1426 | 0.2928 | Alta similitud textual en campos principales del catalogo. |
| 5 | King's Castle | Castle | 99.99 | 8.0 | 869 | 0.3236 | Alta similitud textual en campos principales del catalogo. |
| 6 | Hogwarts Castle | Harry Potter | 469.99 |  | 6020 | 0.2481 | Alta similitud textual en campos principales del catalogo. |
| 7 | Vampyre Castle | Monster Fighters | 99.99 | 9.0 | 949 | 0.2448 | Alta similitud textual en campos principales del catalogo. |
| 8 | Medieval Blacksmith | Ideas | 179.99 | 18.0 | 2164 | 0.2421 | Alta similitud textual en campos principales del catalogo. |
| 9 | Castle of the Forsaken Emperor | Ninjago | 99.99 | 9.0 | 1218 | 0.2417 | Alta similitud textual en campos principales del catalogo. |
| 10 | Breakout from the Goblin King's Fortress | Elves | 69.99 | 8.0 | 695 | 0.2355 | Alta similitud textual en campos principales del catalogo. |

## q09 - algo de harry potter barato

- Language: es
- Expected intent: Harry Potter economico
- Detected filters: `{"max_us_retail_price": 50.0, "theme": "Harry Potter"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Harry Potter Advent Calendar | Harry Potter | 39.99 | 7.0 | 335 | 0.5923 | Coincide con terminos del nombre. |
| 2 | Expecto Patronum | Harry Potter | 19.99 | 7.0 | 121 | 0.4758 | Se alinea con el tema o subtema pedido. |
| 3 | Hogwarts | Harry Potter | 49.99 | 7.0 | 466 | 0.475 | Se alinea con el tema o subtema pedido. |
| 4 | Harry Potter Advent Calendar | Harry Potter | 39.99 | 7.0 | 305 | 0.5896 | Coincide con terminos del nombre. |
| 5 | Freeing Dobby | Harry Potter | 10.99 | 6.0 | 73 | 0.4689 | Se alinea con el tema o subtema pedido. |
| 6 | Hedwig | Harry Potter | 39.99 | 10.0 | 630 | 0.4588 | Se alinea con el tema o subtema pedido. |
| 7 | The Rise of Voldemort | Harry Potter | 19.99 | 7.0 | 184 | 0.4474 | Se alinea con el tema o subtema pedido. |
| 8 | Mini Hogwarts Express | Harry Potter | 4.99 | 6.0 | 64 | 0.4389 | Se alinea con el tema o subtema pedido. |
| 9 | Hogwarts Room of Requirement | Harry Potter | 19.99 | 7.0 | 193 | 0.4344 | Se alinea con el tema o subtema pedido. |
| 10 | Hogwarts: Fluffy Encounter | Harry Potter | 39.99 | 8.0 | 397 | 0.4314 | Se alinea con el tema o subtema pedido. |

## q10 - busco flores para decorar

- Language: es
- Expected intent: Botanicals, flores o display
- Detected filters: `{}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Floral Art | Art | 79.99 | 18.0 | 2870 | 0.3514 | Alta similitud textual en campos principales del catalogo. |
| 2 | Flower Bouquet | Icons | 59.99 | 18.0 | 756 | 0.3383 | Alta similitud textual en campos principales del catalogo. |
| 3 | Flower Display | Seasonal | 5.99 | 7.0 | 100 | 0.3242 | Alta similitud textual en campos principales del catalogo. |
| 4 | Flower | Baby | 0.0 |  | 1 | 0.2558 | Alta similitud textual en campos principales del catalogo. |
| 5 | Decorator | Collectable Minifigures | 0.0 | 5.0 | 9 | 0.2551 | Alta similitud textual en campos principales del catalogo. |
| 6 | Trees and Flowers | Town | 0.0 |  | 12 | 0.2506 | Alta similitud textual en campos principales del catalogo. |
| 7 | Flowers and Watering Can | Promotional | 0.0 | 6.0 | 47 | 0.2441 | Alta similitud textual en campos principales del catalogo. |
| 8 | Olivia's Flower Garden | Friends | 9.99 | 6.0 | 92 | 0.243 | Alta similitud textual en campos principales del catalogo. |
| 9 | Daisy's Beauty Salon | Disney | 9.99 | 5.0 | 98 | 0.2358 | Alta similitud textual en campos principales del catalogo. |
| 10 | Flora's Bubbling Bath | Belville | 0.0 |  | 31 | 0.2318 | Alta similitud textual en campos principales del catalogo. |

## q11 - un tren para coleccionista

- Language: es
- Expected intent: Trenes adultos o coleccionables
- Detected filters: `{"age_group_label": "adult", "theme": "Trains"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |

## q12 - set de dinosaurios para ninos

- Language: es
- Expected intent: Dinosaurios para ninos
- Detected filters: `{"age_group_label": "child"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dinosaur Nursery | Duplo | 19.99 | 2.0 | 27 | 0.4256 | Alta similitud textual en campos principales del catalogo. |
| 2 | T. rex Dinosaur Breakout | Jurassic World | 49.99 | 4.0 | 140 | 0.387 | Alta similitud textual en campos principales del catalogo. |
| 3 | Dino Defense HQ | Dino | 99.99 | 6.0 | 793 | 0.3547 | Alta similitud textual en campos principales del catalogo. |
| 4 | Dinosaur Tub | Duplo | 0.0 | 2.0 | 70 | 0.383 | Alta similitud textual en campos principales del catalogo. |
| 5 | Dinosaur Unikitty | Unikitty | 0.0 | 5.0 | 14 | 0.3041 | Alta similitud textual en campos principales del catalogo. |
| 6 | Dino Explorer | Adventurers | 0.0 | 6.0 | 88 | 0.2766 | Alta similitud textual en campos principales del catalogo. |
| 7 | Stygimoloch Dinosaur Escape | Jurassic World | 39.99 | 4.0 | 129 | 0.3196 | Alta similitud textual en campos principales del catalogo. |
| 8 | Ambush Attack | Dino | 11.99 | 5.0 | 80 | 0.3102 | Alta similitud textual en campos principales del catalogo. |
| 9 | Dino Tracker | Collectable Minifigures | 0.0 | 5.0 | 7 | 0.2514 | Alta similitud textual en campos principales del catalogo. |
| 10 | Rex's Plantimal Ambush | The LEGO Movie 2 | 3.99 | 6.0 | 32 | 0.2297 | Alta similitud textual en campos principales del catalogo. |

## q13 - vehiculo technic no muy caro

- Language: es
- Expected intent: Technic vehiculo precio moderado
- Detected filters: `{"max_us_retail_price": 80.0, "theme": "Technic"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Motor Box | Technic | 29.99 | 8.0 | 93 | 0.4442 | Se alinea con el tema o subtema pedido. |
| 2 | Race Car | Technic | 19.99 | 7.0 | 158 | 0.4413 | Se alinea con el tema o subtema pedido. |
| 3 | WHACK! | Technic | 19.99 |  | 135 | 0.4334 | Se alinea con el tema o subtema pedido. |
| 4 | BASH! | Technic | 19.99 |  | 139 | 0.4286 | Se alinea con el tema o subtema pedido. |
| 5 | Motorbike | Technic | 39.99 | 9.0 | 467 | 0.4249 | Se alinea con el tema o subtema pedido. |
| 6 | Ducati Panigale V4 R | Technic | 79.99 | 10.0 | 646 | 0.4245 | Se alinea con el tema o subtema pedido. |
| 7 | Fire Truck | Technic | 74.99 | 8.0 | 1035 | 0.4226 | Se alinea con el tema o subtema pedido. |
| 8 | Extreme Cruiser | Technic | 59.99 | 9.0 | 590 | 0.419 | Se alinea con el tema o subtema pedido. |
| 9 | Go-Kart | Technic | 14.99 | 8.0 | 144 | 0.4152 | Se alinea con el tema o subtema pedido. |
| 10 | Dirt Bike | Technic | 24.99 |  | 248 | 0.4142 | Se alinea con el tema o subtema pedido. |

## q14 - regalo lego para 5 anos

- Language: es
- Expected intent: Regalo para edad 5
- Detected filters: `{"age_group_label": "child", "max_agerange_min": 5}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | My First Shop | Duplo | 24.99 | 2.0 | 39 | 0.2785 | Se ajusta a la edad indicada. |
| 2 | Party Gift Shop | Friends | 4.99 | 5.0 | 52 | 0.271 | Se ajusta a la edad indicada. |
| 3 | Babysitter | Collectable Minifigures | 3.99 | 5.0 | 6 | 0.2691 | Se ajusta a la edad indicada. |
| 4 | Starter Set 300 | Basic | 0.0 | 3.0 | 253 | 0.2582 | Se ajusta a la edad indicada. |
| 5 | LEGO City Starter Set | City | 29.99 | 5.0 | 242 | 0.2565 | Se ajusta a la edad indicada. |
| 6 | My First LEGO Set | Bricks and More | 14.99 | 4.0 | 231 | 0.2552 | Se ajusta a la edad indicada. |
| 7 | Bricks and Ideas | Classic | 9.99 | 4.0 | 123 | 0.2527 | Se ajusta a la edad indicada. |
| 8 | My First Playhouse | Duplo | 19.99 | 1.0 | 25 | 0.2761 | Se ajusta a la edad indicada. |
| 9 | LEGO City Starter Set | City | 29.99 | 5.0 | 272 | 0.2524 | Se ajusta a la edad indicada. |
| 10 | Creative Fun | Classic | 39.99 | 4.0 | 900 | 0.2513 | Se ajusta a la edad indicada. |

## q15 - ciudad con policias

- Language: es
- Expected intent: City policia
- Detected filters: `{"theme": "City"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Police Station | City | 69.99 |  | 586 | 0.5421 | Se alinea con el tema o subtema pedido. |
| 2 | City Police Super Pack | City | 0.0 |  | 650 | 0.5239 | Coincide con terminos del nombre. |
| 3 | Police Patrol Car | City | 9.99 | 5.0 | 92 | 0.4844 | Se alinea con el tema o subtema pedido. |
| 4 | Become my City Hero | City | 0.0 |  | 85 | 0.4749 | Coincide con terminos del nombre. |
| 5 | Policeman and Robber | City | 0.0 |  | 2 | 0.4441 | Se alinea con el tema o subtema pedido. |
| 6 | Police Station | City | 99.99 | 6.0 | 894 | 0.5343 | Se alinea con el tema o subtema pedido. |
| 7 | City Police Value Pack | City | 0.0 |  | 676 | 0.5105 | Coincide con terminos del nombre. |
| 8 | Police Station | City | 99.99 | 6.0 | 743 | 0.5338 | Se alinea con el tema o subtema pedido. |
| 9 | City Police Value Pack | City | 0.0 | 5.0 | 518 | 0.4976 | Coincide con terminos del nombre. |
| 10 | Police Station | City | 99.99 | 6.0 | 783 | 0.5337 | Se alinea con el tema o subtema pedido. |

## q16 - big technic car for adults

- Language: en
- Expected intent: Technic adult car
- Detected filters: `{"min_pieces": 500, "theme": "Technic"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Super Car | Technic | 119.99 | 11.0 | 1281 | 0.6024 | Coincide con terminos del nombre. |
| 2 | Super Car | Technic | 0.0 |  | 1343 | 0.5644 | Coincide con terminos del nombre. |
| 3 | Car Transporter | Technic | 179.99 | 11.0 | 2493 | 0.5638 | Coincide con terminos del nombre. |
| 4 | Rally Car | Technic | 109.99 |  | 1005 | 0.5536 | Coincide con terminos del nombre. |
| 5 | 24 Hours Race Car | Technic | 129.99 | 11.0 | 1219 | 0.5503 | Coincide con terminos del nombre. |
| 6 | Test Car | Technic | 0.0 |  | 900 | 0.5402 | Coincide con terminos del nombre. |
| 7 | Car Chassis | Technic | 0.0 |  | 601 | 0.5294 | Coincide con terminos del nombre. |
| 8 | Car Chassis | Technic | 0.0 |  | 668 | 0.5287 | Coincide con terminos del nombre. |
| 9 | 3-In-1 Car | Technic | 0.0 |  | 734 | 0.5221 | Coincide con terminos del nombre. |
| 10 | McLaren Formula 1 Race Car | Technic | 199.99 | 18.0 | 1432 | 0.4804 | Coincide con terminos del nombre. |

## q17 - cheap star wars set

- Language: en
- Expected intent: Budget Star Wars
- Detected filters: `{"max_us_retail_price": 50.0, "theme": "Star Wars"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Star Wars Advent Calendar | Star Wars | 39.99 |  | 280 | 0.5879 | Coincide con terminos del nombre. |
| 2 | AT-RT | Star Wars | 19.99 | 7.0 | 222 | 0.5715 | Se alinea con el tema o subtema pedido. |
| 3 | Death Star Cannon | Star Wars | 19.99 | 7.0 | 159 | 0.4936 | Coincide con terminos del nombre. |
| 4 | AT-ST | Star Wars | 19.99 |  | 244 | 0.4911 | Se alinea con el tema o subtema pedido. |
| 5 | Rey | Star Wars | 24.99 | 8.0 | 85 | 0.4786 | Se alinea con el tema o subtema pedido. |
| 6 | AAT | Star Wars | 24.99 | 7.0 | 251 | 0.4772 | Se alinea con el tema o subtema pedido. |
| 7 | StarScavenger | Star Wars | 49.99 | 8.0 | 558 | 0.4706 | Se alinea con el tema o subtema pedido. |
| 8 | Star Wars Advent Calendar | Star Wars | 39.99 |  | 335 | 0.5866 | Coincide con terminos del nombre. |
| 9 | Sandspeeder | Star Wars | 29.99 | 7.0 | 278 | 0.466 | Se alinea con el tema o subtema pedido. |
| 10 | Slave I | Star Wars | 49.99 | 8.0 | 537 | 0.4593 | Se alinea con el tema o subtema pedido. |

## q18 - lego set for small child

- Language: en
- Expected intent: Young child set
- Detected filters: `{"age_group_label": "child", "max_pieces": 250}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Fire Starter Set | City | 9.99 | 5.0 | 90 | 0.5797 | Coincide con terminos del nombre. |
| 2 | Starter Set | Ninjago | 19.99 | 6.0 | 62 | 0.5719 | Coincide con terminos del nombre. |
| 3 | Space Starter Set | City | 9.99 | 5.0 | 107 | 0.556 | Coincide con terminos del nombre. |
| 4 | Toddler Starter Building Set | Duplo | 19.99 | 1.0 | 37 | 0.4753 | Coincide con terminos del nombre. |
| 5 | LEGO City Starter Set | City | 29.99 | 5.0 | 242 | 0.5375 | Coincide con terminos del nombre. |
| 6 | Jungle Starter Set | City | 9.99 | 5.0 | 88 | 0.5012 | Coincide con terminos del nombre. |
| 7 | Spinjitzu Starter Set | Ninjago | 19.99 | 6.0 | 57 | 0.4896 | Coincide con terminos del nombre. |
| 8 | My First LEGO Set | Bricks and More | 14.99 | 4.0 | 231 | 0.3172 | Coincide con terminos del nombre. |
| 9 | Basic Set | Basic | 0.0 | 3.0 | 17 | 0.3113 | Coincide con terminos del nombre. |
| 10 | Demolition Starter Set | City | 9.99 | 5.0 | 85 | 0.4991 | Coincide con terminos del nombre. |

## q19 - difficult build with many pieces

- Language: en
- Expected intent: Advanced or expert build
- Detected filters: `{"difficulty": "advanced", "min_pieces": 500}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Shuttle Adventure | Advanced models | 99.99 | 16.0 | 1204 | 0.4075 | Se alinea con el tema o subtema pedido. |
| 2 | Vader's TIE Advanced | Star Wars | 99.99 | 14.0 | 1212 | 0.3641 | Coincide con terminos del nombre. |
| 3 | Holiday Train | Advanced models | 89.99 |  | 965 | 0.4052 | Se alinea con el tema o subtema pedido. |
| 4 | Sceneries Set | Education | 0.0 |  | 1207 | 0.2991 | Coincide con terminos del nombre. |
| 5 | Basic Set #8 | Universal Building Set | 0.0 |  | 776 | 0.2945 | Coincide con terminos del nombre. |
| 6 | Medium LEGO DACTA Basic Set | Dacta | 0.0 |  | 822 | 0.2799 | Coincide con terminos del nombre. |
| 7 | Creator Box Set | Creator | 0.0 |  | 500 | 0.2785 | Coincide con terminos del nombre. |
| 8 | Farm Set | Building Set with People | 0.0 |  | 526 | 0.2736 | Coincide con terminos del nombre. |
| 9 | Basic Building Set | Basic | 0.0 |  | 635 | 0.2723 | Coincide con terminos del nombre. |
| 10 | 857 Piece Basic Set | Samsonite | 0.0 |  | 857 | 0.2661 | Coincide con terminos del nombre. |

## q20 - spaceship model

- Language: en
- Expected intent: Space or Star Wars ship
- Detected filters: `{}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Benny's Spaceship, Spaceship, SPACESHIP! | The LEGO Movie | 99.99 | 9.0 | 940 | 0.5243 | Alta similitud textual en campos principales del catalogo. |
| 2 | XL-15 Spaceship | Disney | 49.99 | 8.0 | 497 | 0.5082 | Coincide con terminos del nombre. |
| 3 | The Milano Spaceship Rescue | Marvel Super Heroes | 74.99 | 8.0 | 665 | 0.4222 | Coincide con terminos del nombre. |
| 4 | Buzz's Star Command Spaceship | Toy Story | 29.99 | 7.0 | 257 | 0.4042 | Coincide con terminos del nombre. |
| 5 | Shuttle Expedition | Advanced models | 99.99 | 16.0 | 1230 | 0.3495 | Encaja con el tipo general de set. |
| 6 | Ship | Creator | 0.0 |  | 12 | 0.3466 | Encaja con el tipo general de set. |
| 7 | Super Model Building Instruction | Space | 0.0 |  | 1 | 0.3425 | Coincide con terminos del nombre. |
| 8 | Sea Jet | Model Team | 0.0 |  | 401 | 0.3325 | Se alinea con el tema o subtema pedido. |
| 9 | Cargo Ship | Basic | 0.0 |  | 31 | 0.3266 | Se alinea con el tema o subtema pedido. |
| 10 | Viking Ship | Promotional | 0.0 |  | 54 | 0.2812 | Se alinea con el tema o subtema pedido. |

## q21 - display set for collectors

- Language: en
- Expected intent: Adult display or collectible model
- Detected filters: `{"age_group_label": "adult"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Hogwarts Express - Collectors' Edition | Harry Potter | 499.99 | 18.0 | 5129 | 0.2206 | Alta similitud textual en campos principales del catalogo. |
| 2 | Imperial Flagship | Advanced models | 179.99 | 14.0 | 1664 | 0.1992 | Alta similitud textual en campos principales del catalogo. |
| 3 | Ultimate Collector's Millennium Falcon | Star Wars | 499.99 | 16.0 | 5197 | 0.1932 | Alta similitud textual en campos principales del catalogo. |
| 4 | Boutique Hotel | Icons | 229.99 | 18.0 | 3066 | 0.191 | Alta similitud textual en campos principales del catalogo. |
| 5 | Jim Lee Batman Collection | Art | 119.99 | 18.0 | 4167 | 0.1826 | Alta similitud textual en campos principales del catalogo. |
| 6 | Batman Classic TV Series - Batcave | DC Comics Super Heroes | 269.99 | 14.0 | 2526 | 0.1789 | Alta similitud textual en campos principales del catalogo. |
| 7 | The Guardians' Ship | Marvel Super Heroes | 159.99 | 14.0 | 1901 | 0.1644 | Alta similitud textual en campos principales del catalogo. |
| 8 | Cosmic Cardboard Adventures | Ideas | 0.0 | 18.0 | 203 | 0.1567 | Alta similitud textual en campos principales del catalogo. |
| 9 | Grand Carousel | Advanced models | 249.99 | 16.0 | 3263 | 0.1901 | Alta similitud textual en campos principales del catalogo. |
| 10 | Modular LEGO Store | Bricklink | 0.0 | 18.0 | 2149 | 0.1349 | Alta similitud textual en campos principales del catalogo. |

## q22 - affordable car set

- Language: en
- Expected intent: Budget vehicle or car
- Detected filters: `{"max_us_retail_price": 80.0}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Small Car | City | 4.99 | 5.0 | 43 | 0.3643 | Coincide con terminos del nombre. |
| 2 | Mini Sports Car | Creator | 5.99 | 6.0 | 70 | 0.3283 | Coincide con terminos del nombre. |
| 3 | My First Race Car | Duplo | 4.99 | 1.0 | 6 | 0.3237 | Coincide con terminos del nombre. |
| 4 | Race Car | Technic | 19.99 | 7.0 | 158 | 0.3089 | Coincide con terminos del nombre. |
| 5 | Fire Car | City | 3.99 |  | 46 | 0.3579 | Coincide con terminos del nombre. |
| 6 | Race Car Driver | Collectable Minifigures | 2.99 | 5.0 | 7 | 0.3022 | Coincide con terminos del nombre. |
| 7 | Custom Car Garage | Factory | 69.99 | 10.0 | 893 | 0.2913 | Coincide con terminos del nombre. |
| 8 | Ninja Tuner Car | Ninjago | 39.99 | 8.0 | 419 | 0.2844 | Coincide con terminos del nombre. |
| 9 | Race Car Rally | Juniors | 29.99 | 4.0 | 350 | 0.2775 | Coincide con terminos del nombre. |
| 10 | Bowser Jr.'s Clown Car | Super Mario | 9.99 |  | 84 | 0.2768 | Coincide con terminos del nombre. |

## q23 - harry potter castle

- Language: en
- Expected intent: Harry Potter castle
- Detected filters: `{"theme": "Harry Potter"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Hogwarts Castle | Harry Potter | 469.99 |  | 6020 | 0.5923 | Coincide con terminos del nombre. |
| 2 | Hogwarts Castle | Harry Potter | 89.99 | 7.0 | 943 | 0.5658 | Coincide con terminos del nombre. |
| 3 | Hogwarts Castle | Harry Potter | 0.0 |  | 944 | 0.5599 | Coincide con terminos del nombre. |
| 4 | Hogwarts Castle | Harry Potter | 0.0 |  | 682 | 0.5557 | Coincide con terminos del nombre. |
| 5 | Harry Potter Mosaic | Harry Potter | 0.0 |  | 2308 | 0.5473 | Coincide con terminos del nombre. |
| 6 | Harry Potter Advent Calendar | Harry Potter | 44.99 | 7.0 | 334 | 0.5307 | Coincide con terminos del nombre. |
| 7 | Harry Potter: Build Your Own Adventure parts | Harry Potter | 0.0 | 6.0 | 101 | 0.4776 | Coincide con terminos del nombre. |
| 8 | Hogwarts Clock Tower | Harry Potter | 89.99 |  | 922 | 0.46 | Se alinea con el tema o subtema pedido. |
| 9 | Hogwarts | Harry Potter | 49.99 | 7.0 | 466 | 0.4552 | Se alinea con el tema o subtema pedido. |
| 10 | Dobby's Release | Harry Potter | 0.0 |  | 70 | 0.4533 | Se alinea con el tema o subtema pedido. |

## q24 - train set with minifigures

- Language: en
- Expected intent: Train with minifigures
- Detected filters: `{"theme": "Trains"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Train Cars | Trains | 0.0 |  | 378 | 0.5468 | Coincide con terminos del nombre. |
| 2 | Freight Train Set | Trains | 0.0 |  | 509 | 0.4849 | Coincide con terminos del nombre. |
| 3 | Classic Train | Trains | 0.0 |  | 281 | 0.5363 | Coincide con terminos del nombre. |
| 4 | 12V Electric Train with 2 Wagons | Trains | 0.0 |  | 151 | 0.3686 | Coincide con terminos del nombre. |
| 5 | Classic Freight Train | Trains | 0.0 |  | 608 | 0.3656 | Coincide con terminos del nombre. |
| 6 | Western Train | Trains | 0.0 |  | 291 | 0.4779 | Coincide con terminos del nombre. |
| 7 | 12V Train Replacement Parts Retailer Pack | Trains | 0.0 |  | 0 | 0.2924 | Coincide con terminos del nombre. |
| 8 | Train Station | Trains | 0.0 |  | 236 | 0.5279 | Coincide con terminos del nombre. |
| 9 | Steam Cargo Train Set | Trains | 0.0 |  | 495 | 0.4769 | Coincide con terminos del nombre. |
| 10 | Train Station | Trains | 0.0 |  | 599 | 0.5276 | Coincide con terminos del nombre. |

## q25 - architecture landmark for adults

- Language: en
- Expected intent: Architecture landmark adult
- Detected filters: `{"theme": "Architecture"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Louvre | Architecture | 59.99 | 12.0 | 695 | 0.5585 | Se alinea con el tema o subtema pedido. |
| 2 | Studio | Architecture | 159.99 | 16.0 | 1210 | 0.4557 | Se alinea con el tema o subtema pedido. |
| 3 | Dubai | Architecture | 59.99 | 16.0 | 740 | 0.4406 | Se alinea con el tema o subtema pedido. |
| 4 | Imperial Hotel | Architecture | 129.99 | 12.0 | 1188 | 0.4311 | Se alinea con el tema o subtema pedido. |
| 5 | Sungnyemun | Architecture | 34.99 | 12.0 | 325 | 0.5414 | Se alinea con el tema o subtema pedido. |
| 6 | Paris | Architecture | 49.99 |  | 649 | 0.4302 | Se alinea con el tema o subtema pedido. |
| 7 | Rockefeller Center | Architecture | 39.99 | 10.0 | 240 | 0.4278 | Se alinea con el tema o subtema pedido. |
| 8 | Willis Tower | Architecture | 19.99 | 10.0 | 69 | 0.5337 | Se alinea con el tema o subtema pedido. |
| 9 | Venice | Architecture | 29.99 | 12.0 | 212 | 0.4296 | Se alinea con el tema o subtema pedido. |
| 10 | Villa Savoye | Architecture | 69.99 | 12.0 | 660 | 0.4232 | Se alinea con el tema o subtema pedido. |

## q26 - beginner lego set

- Language: en
- Expected intent: Beginner or starter set
- Detected filters: `{"difficulty": "beginner", "max_pieces": 149}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Starter Set | Ninjago | 19.99 | 6.0 | 62 | 0.5469 | Coincide con terminos del nombre. |
| 2 | Fire Starter Set | City | 9.99 | 5.0 | 90 | 0.546 | Coincide con terminos del nombre. |
| 3 | Starter Set | Duplo | 0.0 |  | 23 | 0.5369 | Coincide con terminos del nombre. |
| 4 | Space Starter Set | City | 9.99 | 5.0 | 107 | 0.5253 | Coincide con terminos del nombre. |
| 5 | Train Starter Set | Duplo | 49.99 |  | 65 | 0.5072 | Coincide con terminos del nombre. |
| 6 | Stack 'n' Learn Starter Set | Primo | 0.0 |  | 6 | 0.4541 | Coincide con terminos del nombre. |
| 7 | LEGO Soft Starter Set | Dacta | 0.0 |  | 84 | 0.4444 | Coincide con terminos del nombre. |
| 8 | Soft Starter Set | Education | 0.0 |  | 84 | 0.4415 | Coincide con terminos del nombre. |
| 9 | Multi Model Starter Set | Technic | 0.0 |  | 118 | 0.441 | Coincide con terminos del nombre. |
| 10 | Intelligent Train Starter Set | Explore | 0.0 |  | 25 | 0.4236 | Coincide con terminos del nombre. |
