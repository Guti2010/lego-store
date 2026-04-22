# LEGO Recommender Manual Evaluation (current)

Top K: 10

Use `manual_relevance` in the CSV with a compact scale such as 0=irrelevant, 1=partial, 2=relevant.

## q01 - quiero un technic grande para adulto

- Language: es
- Expected intent: Technic, adulto, muchas piezas
- Detected filters: `{"age_group_label": "adult", "min_pieces": 500, "theme": "Technic"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | BMW M 1000 RR | Technic | 249.99 | 18.0 | 1920 | 0.883 | Se alinea con el tema o subtema pedido. |
| 2 | Cat D11 Bulldozer | Technic | 499.99 | 18.0 | 3854 | 0.8737 | Se alinea con el tema o subtema pedido. |
| 3 | Lamborghini Sián FKP 37 | Technic | 449.99 | 18.0 | 3696 | 0.8418 | Se alinea con el tema o subtema pedido. |
| 4 | Porsche 911 GT3 RS | Technic | 299.99 | 16.0 | 2704 | 0.8194 | Se alinea con el tema o subtema pedido. |
| 5 | Ferrari 488 GTE 'AF Corse #51' | Technic | 199.99 | 18.0 | 1677 | 0.8132 | Se alinea con el tema o subtema pedido. |
| 6 | Bugatti Chiron | Technic | 349.99 | 16.0 | 3599 | 0.8102 | Se alinea con el tema o subtema pedido. |
| 7 | McLaren Formula 1 Race Car | Technic | 199.99 | 18.0 | 1432 | 0.8098 | Se alinea con el tema o subtema pedido. |
| 8 | Ford F-150 Raptor | Technic | 99.99 | 18.0 | 1379 | 0.8033 | Se alinea con el tema o subtema pedido. |
| 9 | Ferrari Daytona SP3 | Technic | 449.99 | 18.0 | 3778 | 0.7983 | Se alinea con el tema o subtema pedido. |

## q02 - algo barato de star wars

- Language: es
- Expected intent: Star Wars economico
- Detected filters: `{"max_us_retail_price": 50.0, "theme": "Star Wars"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | AT-RT | Star Wars | 19.99 | 7.0 | 222 | 1.2288 | Se alinea con el tema o subtema pedido. |
| 2 | Star Wars Advent Calendar | Star Wars | 39.99 |  | 280 | 1.2215 | Coincide con terminos del nombre. |
| 3 | Star Wars Advent Calendar | Star Wars | 39.99 |  | 335 | 1.2206 | Coincide con terminos del nombre. |
| 4 | Death Star Escape | Star Wars | 29.99 | 7.0 | 329 | 1.0465 | Coincide con terminos del nombre. |
| 5 | HH-87 Starhopper | Star Wars | 39.99 |  | 362 | 1.1398 | Se alinea con el tema o subtema pedido. |
| 6 | K-2SO | Star Wars | 24.99 | 9.0 | 169 | 1.0159 | Se alinea con el tema o subtema pedido. |
| 7 | TIE Interceptor & Death Star | Star Wars | 9.99 | 6.0 | 65 | 0.9813 | Coincide con terminos del nombre. |
| 8 | Star Destroyer Microfighter | Star Wars | 9.99 | 6.0 | 97 | 0.9787 | Coincide con terminos del nombre. |
| 9 | Sandspeeder | Star Wars | 29.99 | 7.0 | 278 | 0.9615 | Se alinea con el tema o subtema pedido. |
| 10 | StarScavenger | Star Wars | 49.99 | 8.0 | 558 | 0.953 | Se alinea con el tema o subtema pedido. |

## q03 - un set para nino pequeno

- Language: es
- Expected intent: Set infantil o para edad baja
- Detected filters: `{"age_group_label": "child", "max_agerange_min": 6}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Fire Starter Set | City | 9.99 | 5.0 | 90 | 1.0273 | Coincide con terminos del nombre. |
| 2 | Starter Set | Ninjago | 19.99 | 6.0 | 62 | 1.0091 | Coincide con terminos del nombre. |
| 3 | Space Starter Set | City | 9.99 | 5.0 | 107 | 0.9673 | Coincide con terminos del nombre. |
| 4 | Starter Set 300 | Basic | 0.0 | 3.0 | 253 | 0.9004 | Coincide con terminos del nombre. |
| 5 | Fire Starter Set | City | 9.99 | 5.0 | 92 | 1.027 | Coincide con terminos del nombre. |
| 6 | LEGO City Starter Set | City | 29.99 | 5.0 | 242 | 0.8956 | Coincide con terminos del nombre. |
| 7 | Spinjitzu Starter Set | Ninjago | 19.99 | 6.0 | 57 | 0.8736 | Coincide con terminos del nombre. |
| 8 | Police Starter Set | City | 9.99 | 5.0 | 80 | 0.8944 | Coincide con terminos del nombre. |
| 9 | Toddler Starter Building Set | Duplo | 19.99 | 1.0 | 37 | 0.686 | Coincide con terminos del nombre. |
| 10 | LEGO City Starter Set | City | 29.99 | 5.0 | 272 | 0.8913 | Coincide con terminos del nombre. |

## q04 - algo de carros

- Language: es
- Expected intent: Vehiculos o autos
- Detected filters: `{}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Grem | Cars | 0.0 | 6.0 | 52 | 1.2913 | Se alinea con el tema o subtema pedido. |
| 2 | Jeff Gorvette | Cars | 6.99 | 5.0 | 54 | 1.2155 | Se alinea con el tema o subtema pedido. |
| 3 | Creative Cars | Duplo | 19.99 | 1.0 | 40 | 0.8262 | Coincide con terminos del nombre. |
| 4 | Racing Cars | City | 29.99 | 5.0 | 190 | 0.8137 | Coincide con terminos del nombre. |
| 5 | Cars Building Set | Bricks and More | 9.99 | 4.0 | 139 | 0.7976 | Coincide con terminos del nombre. |
| 6 | Train Cars | Trains | 0.0 |  | 378 | 0.7943 | Coincide con terminos del nombre. |
| 7 | How to Build Brick Cars: Detailed LEGO Designs for Sports Cars, Race Cars, and Muscle Cars | Books | 0.0 |  | 0 | 0.7821 | Coincide con terminos del nombre. |
| 8 | Cool Cars | Creator | 12.99 |  | 206 | 0.7743 | Coincide con terminos del nombre. |
| 9 | Race Cars | Duplo | 49.99 | 2.0 | 44 | 0.8202 | Coincide con terminos del nombre. |
| 10 | Super Pack 3 in 1 | Cars | 0.0 | 7.0 | 823 | 0.8594 | Se alinea con el tema o subtema pedido. |

## q05 - quiero una nave espacial

- Language: es
- Expected intent: Nave, espacio o Star Wars
- Detected filters: `{}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Space Speeder | Space | 3.49 | 5.0 | 14 | 1.0582 | Coincide con terminos del nombre. |
| 2 | Space Police Car | Space | 0.0 |  | 23 | 0.9741 | Coincide con terminos del nombre. |
| 3 | Space Lock-Up Isolation Base | Space | 0.0 |  | 253 | 0.9228 | Coincide con terminos del nombre. |
| 4 | Space Spider | Space | 0.0 |  | 45 | 0.8841 | Coincide con terminos del nombre. |
| 5 | Space Swarmer | Space | 11.99 | 7.0 | 86 | 0.8803 | Coincide con terminos del nombre. |
| 6 | Space minifigures | Space | 0.0 |  | 4 | 0.8755 | Coincide con terminos del nombre. |
| 7 | Space Digger | Space | 0.0 |  | 33 | 0.8726 | Coincide con terminos del nombre. |
| 8 | Space Plane | Space | 0.0 |  | 19 | 0.8649 | Coincide con terminos del nombre. |
| 9 | Space Jet | Space | 0.0 |  | 23 | 0.8539 | Coincide con terminos del nombre. |
| 10 | Space Police Central | Space | 79.99 | 8.0 | 631 | 0.9708 | Coincide con terminos del nombre. |

## q06 - quiero algo dificil para construir

- Language: es
- Expected intent: Set avanzado, experto o muchas piezas
- Detected filters: `{"difficulty": "advanced", "min_pieces": 500}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Vader's TIE Advanced | Star Wars | 99.99 | 14.0 | 1212 | 0.679 | Coincide con terminos del nombre. |
| 2 | Shuttle Adventure | Advanced models | 99.99 | 16.0 | 1204 | 0.6515 | Se alinea con el tema o subtema pedido. |
| 3 | Wright Flyer | Advanced models | 0.0 | 12.0 | 670 | 0.6238 | Se alinea con el tema o subtema pedido. |
| 4 | Vader's TIE Advanced vs. A-wing Starfighter | Star Wars | 89.99 | 9.0 | 702 | 0.5936 | Coincide con terminos del nombre. |
| 5 | Holiday Train | Advanced models | 89.99 |  | 965 | 0.6224 | Se alinea con el tema o subtema pedido. |
| 6 | Market Street | Advanced models | 89.99 | 10.0 | 1248 | 0.5845 | Se alinea con el tema o subtema pedido. |
| 7 | Farm Set | Building Set with People | 0.0 |  | 526 | 0.3383 | Coincide con terminos del nombre. |
| 8 | Basic Set #8 | Universal Building Set | 0.0 |  | 776 | 0.3371 | Coincide con terminos del nombre. |
| 9 | Volkswagen T1 Camper Van | Advanced models | 119.99 | 16.0 | 1334 | 0.5241 | Se alinea con el tema o subtema pedido. |
| 10 | Diplomat Set | Samsonite | 0.0 |  | 633 | 0.2967 | Coincide con terminos del nombre. |

## q07 - lego architecture para adulto

- Language: es
- Expected intent: Architecture adulto
- Detected filters: `{"age_group_label": "adult", "theme": "Architecture"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Dubai | Architecture | 59.99 | 16.0 | 740 | 1.1429 | Se alinea con el tema o subtema pedido. |
| 2 | Fallingwater | Architecture | 99.99 | 16.0 | 811 | 1.1114 | Se alinea con el tema o subtema pedido. |
| 3 | Studio | Architecture | 159.99 | 16.0 | 1210 | 1.0856 | Se alinea con el tema o subtema pedido. |
| 4 | Trafalgar Square | Architecture | 79.99 | 16.0 | 1197 | 0.9875 | Se alinea con el tema o subtema pedido. |
| 5 | Robie House | Architecture | 199.99 | 16.0 | 2276 | 1.1013 | Se alinea con el tema o subtema pedido. |
| 6 | Tokyo | Architecture | 59.99 | 16.0 | 547 | 0.9939 | Se alinea con el tema o subtema pedido. |
| 7 | The White House | Architecture | 99.99 | 18.0 | 1483 | 0.9814 | Se alinea con el tema o subtema pedido. |
| 8 | Singapore | Architecture | 59.99 | 18.0 | 827 | 0.9705 | Se alinea con el tema o subtema pedido. |
| 9 | The Great Pyramid of Giza | Architecture | 129.99 | 18.0 | 1476 | 0.9138 | Se alinea con el tema o subtema pedido. |
| 10 | Taj Mahal | Architecture | 119.99 | 18.0 | 2022 | 0.9046 | Se alinea con el tema o subtema pedido. |

## q08 - castillo grande con muchas piezas

- Language: es
- Expected intent: Castillos grandes o detallados
- Detected filters: `{"min_pieces": 500}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | King's Castle | Castle | 99.99 | 7.0 | 996 | 0.1323 | Alta similitud textual en campos principales del catalogo. |
| 2 | Lion Knights' Castle | Icons | 399.99 | 18.0 | 4514 | 0.1022 | Alta similitud textual en campos principales del catalogo. |
| 3 | The Ice Castle | Disney | 219.99 | 14.0 | 1709 | 0.0977 | Alta similitud textual en campos principales del catalogo. |
| 4 | Castle | Castle | 0.0 |  | 767 | 0.1277 | Alta similitud textual en campos principales del catalogo. |
| 5 | King Pig's Castle | The Angry Birds Movie | 89.99 | 8.0 | 859 | 0.0761 | Alta similitud textual en campos principales del catalogo. |
| 6 | Darth Vader's Castle | Star Wars | 129.99 | 9.0 | 1060 | 0.0755 | Alta similitud textual en campos principales del catalogo. |
| 7 | Bastion | Overwatch | 49.99 | 10.0 | 602 | 0.0751 | Alta similitud textual en campos principales del catalogo. |
| 8 | Hogwarts Castle | Harry Potter | 469.99 |  | 6020 | 0.0748 | Alta similitud textual en campos principales del catalogo. |
| 9 | Medieval Castle | Creator | 99.99 | 9.0 | 1426 | 0.0733 | Alta similitud textual en campos principales del catalogo. |
| 10 | Mystery Castle | Hidden Side | 99.99 | 9.0 | 1035 | 0.072 | Alta similitud textual en campos principales del catalogo. |

## q09 - algo de harry potter barato

- Language: es
- Expected intent: Harry Potter economico
- Detected filters: `{"max_us_retail_price": 50.0, "theme": "Harry Potter"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Harry Potter Advent Calendar | Harry Potter | 39.99 | 7.0 | 274 | 1.3653 | Coincide con terminos del nombre. |
| 2 | Harry Potter Advent Calendar | Harry Potter | 39.99 | 7.0 | 305 | 1.3652 | Coincide con terminos del nombre. |
| 3 | Expecto Patronum | Harry Potter | 19.99 | 7.0 | 121 | 1.0289 | Se alinea con el tema o subtema pedido. |
| 4 | Harry Potter Advent Calendar | Harry Potter | 39.99 | 7.0 | 335 | 1.3651 | Coincide con terminos del nombre. |
| 5 | Hedwig | Harry Potter | 39.99 | 10.0 | 630 | 0.9882 | Se alinea con el tema o subtema pedido. |
| 6 | Hogwarts | Harry Potter | 49.99 | 7.0 | 466 | 0.9848 | Se alinea con el tema o subtema pedido. |
| 7 | Freeing Dobby | Harry Potter | 10.99 | 6.0 | 73 | 0.9776 | Se alinea con el tema o subtema pedido. |
| 8 | The Rise of Voldemort | Harry Potter | 19.99 | 7.0 | 184 | 0.9367 | Se alinea con el tema o subtema pedido. |
| 9 | Hogwarts Carriage and Thestrals | Harry Potter | 19.99 | 7.0 | 121 | 0.9174 | Se alinea con el tema o subtema pedido. |
| 10 | Mini Hogwarts Express | Harry Potter | 4.99 | 6.0 | 64 | 0.9088 | Se alinea con el tema o subtema pedido. |

## q10 - busco flores para decorar

- Language: es
- Expected intent: Botanicals, flores o display
- Detected filters: `{}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Decorator | Collectable Minifigures | 0.0 | 5.0 | 9 | 0.3017 | Alta similitud textual en campos principales del catalogo. |
| 2 | Decorating the Tree | Seasonal | 7.99 | 7.0 | 110 | 0.2726 | Alta similitud textual en campos principales del catalogo. |
| 3 | Starry Decoration Set | Clikits | 0.0 |  | 70 | 0.2534 | Alta similitud textual en campos principales del catalogo. |
| 4 | Decorated Elements | Service Packs | 0.0 |  | 19 | 0.2364 | Alta similitud textual en campos principales del catalogo. |
| 5 | Christmas Decoration | Promotional | 0.0 |  | 67 | 0.2362 | Alta similitud textual en campos principales del catalogo. |
| 6 | Decorated Elements | Service Packs | 0.0 |  | 28 | 0.2364 | Alta similitud textual en campos principales del catalogo. |
| 7 | Holiday Decoration Kit | Clikits | 0.0 |  | 283 | 0.2247 | Alta similitud textual en campos principales del catalogo. |
| 8 | Birthday Table Decoration | Seasonal | 9.99 | 7.0 | 120 | 0.2084 | Alta similitud textual en campos principales del catalogo. |
| 9 | Decorated Elements | Service Packs | 0.0 |  | 28 | 0.2364 | Alta similitud textual en campos principales del catalogo. |
| 10 | Florida 500 Final Race | Juniors | 49.99 | 5.0 | 266 | 0.1301 | Alta similitud textual en campos principales del catalogo. |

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
| 1 | Dinosaur Tub | Duplo | 0.0 | 2.0 | 70 | 0.403 | Alta similitud textual en campos principales del catalogo. |
| 2 | Dino Defense HQ | Dino | 99.99 | 6.0 | 793 | 0.3266 | Alta similitud textual en campos principales del catalogo. |
| 3 | Dinosaur Nursery | Duplo | 19.99 | 2.0 | 27 | 0.3363 | Alta similitud textual en campos principales del catalogo. |
| 4 | T. rex Dinosaur Breakout | Jurassic World | 49.99 | 4.0 | 140 | 0.2847 | Alta similitud textual en campos principales del catalogo. |
| 5 | Dinosaur Unikitty | Unikitty | 0.0 | 5.0 | 14 | 0.225 | Alta similitud textual en campos principales del catalogo. |
| 6 | Raptor Chase | Dino | 29.99 | 5.0 | 259 | 0.2588 | Alta similitud textual en campos principales del catalogo. |
| 7 | Stygimoloch Dinosaur Escape | Jurassic World | 39.99 | 4.0 | 129 | 0.2249 | Alta similitud textual en campos principales del catalogo. |
| 8 | Ambush Attack | Dino | 11.99 | 5.0 | 80 | 0.2548 | Alta similitud textual en campos principales del catalogo. |
| 9 | Dino Explorer | Adventurers | 0.0 | 6.0 | 88 | 0.1001 | Alta similitud textual en campos principales del catalogo. |
| 10 | Tower Takedown | Dino | 19.99 | 5.0 | 136 | 0.2464 | Alta similitud textual en campos principales del catalogo. |

## q13 - vehiculo technic no muy caro

- Language: es
- Expected intent: Technic vehiculo precio moderado
- Detected filters: `{"max_us_retail_price": 80.0, "theme": "Technic"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | WHACK! | Technic | 19.99 |  | 135 | 0.8844 | Se alinea con el tema o subtema pedido. |
| 2 | Ducati Panigale V4 R | Technic | 79.99 | 10.0 | 646 | 0.8045 | Se alinea con el tema o subtema pedido. |
| 3 | Fire Truck | Technic | 74.99 | 8.0 | 1035 | 0.7818 | Se alinea con el tema o subtema pedido. |
| 4 | Motor Box | Technic | 29.99 | 8.0 | 93 | 0.781 | Se alinea con el tema o subtema pedido. |
| 5 | Tractor | Technic | 9.99 | 7.0 | 104 | 0.7734 | Se alinea con el tema o subtema pedido. |
| 6 | Tractor | Technic | 39.99 | 9.0 | 353 | 0.7686 | Se alinea con el tema o subtema pedido. |
| 7 | Fire Plane | Technic | 49.99 | 9.0 | 578 | 0.7669 | Se alinea con el tema o subtema pedido. |
| 8 | Buggy | Technic | 12.99 | 7.0 | 117 | 0.7607 | Se alinea con el tema o subtema pedido. |
| 9 | Buggy | Technic | 39.99 | 9.0 | 314 | 0.7585 | Se alinea con el tema o subtema pedido. |
| 10 | BASH! | Technic | 19.99 |  | 139 | 0.756 | Se alinea con el tema o subtema pedido. |

## q14 - regalo lego para 5 anos

- Language: es
- Expected intent: Regalo para edad 5
- Detected filters: `{"age_group_label": "child", "max_agerange_min": 5}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Toddler Build and Pull Along | Duplo | 14.99 | 1.0 | 15 | 0.0343 | Se ajusta a la edad indicada. |
| 2 | Intergalactic Girl | Collectable Minifigures | 2.99 | 5.0 | 9 | 0.0315 | Se ajusta a la edad indicada. |
| 3 | Daisy's Beauty Salon | Disney | 9.99 | 5.0 | 98 | 0.0275 | Se ajusta a la edad indicada. |
| 4 | Red | Duplo | 14.99 | 2.0 | 13 | 0.0246 | Se ajusta a la edad indicada. |
| 5 | Dorothy Gale & Toto | Collectable Minifigures | 0.0 | 5.0 | 7 | 0.004 | Se ajusta a la edad indicada. |
| 6 | Fun With Duplo Bricks | Duplo | 29.99 | 2.0 | 90 | 0.0242 | Se ajusta a la edad indicada. |
| 7 | Galaxy Patrol | Collectable Minifigures | 0.0 | 5.0 | 7 | 0.0037 | Se ajusta a la edad indicada. |
| 8 | Duplo Building Fun | Duplo | 29.99 | 1.0 | 81 | 0.0236 | Se ajusta a la edad indicada. |
| 9 | Galaxy Trooper | Collectable Minifigures | 0.0 | 5.0 | 8 | 0.0034 | Se ajusta a la edad indicada. |
| 10 | My First LEGO DUPLO Set | Duplo | 14.99 | 1.0 | 31 | 0.0236 | Se ajusta a la edad indicada. |

## q15 - ciudad con policias

- Language: es
- Expected intent: City policia
- Detected filters: `{"theme": "City"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Capital City | City | 149.99 | 6.0 | 1211 | 1.0124 | Coincide con terminos del nombre. |
| 2 | LEGO City Truck | City | 34.99 | 5.0 | 278 | 0.913 | Coincide con terminos del nombre. |
| 3 | City Police Super Pack | City | 0.0 |  | 650 | 0.9119 | Coincide con terminos del nombre. |
| 4 | City Police Mission Pack | City | 0.0 | 6.0 | 48 | 0.9084 | Coincide con terminos del nombre. |
| 5 | Become my City Hero | City | 0.0 |  | 85 | 0.8712 | Coincide con terminos del nombre. |
| 6 | City House | City | 39.99 | 5.0 | 383 | 0.9242 | Coincide con terminos del nombre. |
| 7 | Design your own LEGO City set | City | 0.0 |  | 0 | 0.7929 | Coincide con terminos del nombre. |
| 8 | City Police Mission Pack | City | 0.0 | 6.0 | 48 | 0.9059 | Coincide con terminos del nombre. |
| 9 | City Police Super Pack 3 in 1 | City | 0.0 | 5.0 | 650 | 0.9055 | Coincide con terminos del nombre. |
| 10 | City Police Super Pack 5 in 1 | City | 0.0 | 5.0 | 828 | 0.9034 | Coincide con terminos del nombre. |

## q16 - big technic car for adults

- Language: en
- Expected intent: Technic adult car
- Detected filters: `{"min_pieces": 500, "theme": "Technic"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 3-In-1 Car | Technic | 0.0 |  | 734 | 1.0259 | Coincide con terminos del nombre. |
| 2 | Super Car | Technic | 119.99 | 11.0 | 1281 | 1.0188 | Coincide con terminos del nombre. |
| 3 | Super Car | Technic | 0.0 |  | 1343 | 0.9851 | Coincide con terminos del nombre. |
| 4 | Test Car | Technic | 0.0 |  | 900 | 0.979 | Coincide con terminos del nombre. |
| 5 | 24 Hours Race Car | Technic | 129.99 | 11.0 | 1219 | 0.9731 | Coincide con terminos del nombre. |
| 6 | Rally Car | Technic | 109.99 |  | 1005 | 0.972 | Coincide con terminos del nombre. |
| 7 | Car Transporter | Technic | 179.99 | 11.0 | 2493 | 0.9446 | Coincide con terminos del nombre. |
| 8 | Car Chassis | Technic | 0.0 |  | 601 | 0.8981 | Coincide con terminos del nombre. |
| 9 | Car Chassis | Technic | 0.0 |  | 668 | 0.8975 | Coincide con terminos del nombre. |
| 10 | McLaren Formula 1 Race Car | Technic | 199.99 | 18.0 | 1432 | 0.8759 | Coincide con terminos del nombre. |

## q17 - cheap star wars set

- Language: en
- Expected intent: Budget Star Wars
- Detected filters: `{"max_us_retail_price": 50.0, "theme": "Star Wars"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | AT-RT | Star Wars | 19.99 | 7.0 | 222 | 1.2288 | Se alinea con el tema o subtema pedido. |
| 2 | Star Wars Advent Calendar | Star Wars | 39.99 |  | 280 | 1.2215 | Coincide con terminos del nombre. |
| 3 | Star Wars Advent Calendar | Star Wars | 39.99 |  | 335 | 1.2206 | Coincide con terminos del nombre. |
| 4 | Death Star Escape | Star Wars | 29.99 | 7.0 | 329 | 1.0465 | Coincide con terminos del nombre. |
| 5 | HH-87 Starhopper | Star Wars | 39.99 |  | 362 | 1.1398 | Se alinea con el tema o subtema pedido. |
| 6 | K-2SO | Star Wars | 24.99 | 9.0 | 169 | 1.0159 | Se alinea con el tema o subtema pedido. |
| 7 | TIE Interceptor & Death Star | Star Wars | 9.99 | 6.0 | 65 | 0.9813 | Coincide con terminos del nombre. |
| 8 | Star Destroyer Microfighter | Star Wars | 9.99 | 6.0 | 97 | 0.9787 | Coincide con terminos del nombre. |
| 9 | Sandspeeder | Star Wars | 29.99 | 7.0 | 278 | 0.9615 | Se alinea con el tema o subtema pedido. |
| 10 | StarScavenger | Star Wars | 49.99 | 8.0 | 558 | 0.953 | Se alinea con el tema o subtema pedido. |

## q18 - lego set for small child

- Language: en
- Expected intent: Young child set
- Detected filters: `{"age_group_label": "child", "max_pieces": 250}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Fire Starter Set | City | 9.99 | 5.0 | 90 | 1.0273 | Coincide con terminos del nombre. |
| 2 | Starter Set | Ninjago | 19.99 | 6.0 | 62 | 1.0091 | Coincide con terminos del nombre. |
| 3 | Space Starter Set | City | 9.99 | 5.0 | 107 | 0.9673 | Coincide con terminos del nombre. |
| 4 | Fire Starter Set | City | 9.99 | 5.0 | 92 | 1.027 | Coincide con terminos del nombre. |
| 5 | LEGO City Starter Set | City | 29.99 | 5.0 | 242 | 0.8956 | Coincide con terminos del nombre. |
| 6 | Spinjitzu Starter Set | Ninjago | 19.99 | 6.0 | 57 | 0.8736 | Coincide con terminos del nombre. |
| 7 | Police Starter Set | City | 9.99 | 5.0 | 80 | 0.8944 | Coincide con terminos del nombre. |
| 8 | Toddler Starter Building Set | Duplo | 19.99 | 1.0 | 37 | 0.686 | Coincide con terminos del nombre. |
| 9 | Demolition Starter Set | City | 9.99 | 5.0 | 85 | 0.8737 | Coincide con terminos del nombre. |
| 10 | Jungle Starter Set | City | 9.99 | 5.0 | 88 | 0.8674 | Coincide con terminos del nombre. |

## q19 - difficult build with many pieces

- Language: en
- Expected intent: Advanced or expert build
- Detected filters: `{"difficulty": "advanced", "min_pieces": 500}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Vader's TIE Advanced | Star Wars | 99.99 | 14.0 | 1212 | 0.679 | Coincide con terminos del nombre. |
| 2 | Shuttle Adventure | Advanced models | 99.99 | 16.0 | 1204 | 0.6515 | Se alinea con el tema o subtema pedido. |
| 3 | Wright Flyer | Advanced models | 0.0 | 12.0 | 670 | 0.6238 | Se alinea con el tema o subtema pedido. |
| 4 | Vader's TIE Advanced vs. A-wing Starfighter | Star Wars | 89.99 | 9.0 | 702 | 0.5936 | Coincide con terminos del nombre. |
| 5 | Holiday Train | Advanced models | 89.99 |  | 965 | 0.6224 | Se alinea con el tema o subtema pedido. |
| 6 | Market Street | Advanced models | 89.99 | 10.0 | 1248 | 0.5845 | Se alinea con el tema o subtema pedido. |
| 7 | Farm Set | Building Set with People | 0.0 |  | 526 | 0.3383 | Coincide con terminos del nombre. |
| 8 | Basic Set #8 | Universal Building Set | 0.0 |  | 776 | 0.3371 | Coincide con terminos del nombre. |
| 9 | Volkswagen T1 Camper Van | Advanced models | 119.99 | 16.0 | 1334 | 0.5241 | Se alinea con el tema o subtema pedido. |
| 10 | Diplomat Set | Samsonite | 0.0 |  | 633 | 0.2967 | Coincide con terminos del nombre. |

## q20 - spaceship model

- Language: en
- Expected intent: Space or Star Wars ship
- Detected filters: `{}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | XL-15 Spaceship | Disney | 49.99 | 8.0 | 497 | 0.8174 | Coincide con terminos del nombre. |
| 2 | Benny's Spaceship, Spaceship, SPACESHIP! | The LEGO Movie | 99.99 | 9.0 | 940 | 0.8163 | Alta similitud textual en campos principales del catalogo. |
| 3 | The Milano Spaceship Rescue | Marvel Super Heroes | 74.99 | 8.0 | 665 | 0.6864 | Coincide con terminos del nombre. |
| 4 | Buzz's Star Command Spaceship | Toy Story | 29.99 | 7.0 | 257 | 0.655 | Coincide con terminos del nombre. |
| 5 | Super Model Building Instruction | Space | 0.0 |  | 1 | 0.503 | Coincide con terminos del nombre. |
| 6 | Model Town House | Creator | 69.99 | 8.0 | 1174 | 0.4526 | Coincide con terminos del nombre. |
| 7 | Super Model Building Instructions | Space | 0.0 |  | 313 | 0.4928 | Coincide con terminos del nombre. |
| 8 | Racing Truck | Model Team | 0.0 |  | 788 | 0.4191 | Se alinea con el tema o subtema pedido. |
| 9 | Cargo Ship | Basic | 0.0 |  | 31 | 0.3965 | Se alinea con el tema o subtema pedido. |
| 10 | Mini-Wheel Model Maker Set 5 (Kraft Velveeta) | Samsonite | 0.0 |  | 2 | 0.373 | Coincide con terminos del nombre. |

## q21 - display set for collectors

- Language: en
- Expected intent: Adult display or collectible model
- Detected filters: `{"age_group_label": "adult"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Disney Castle | Disney | 349.99 | 16.0 | 4080 | 0.061 | Alta similitud textual en campos principales del catalogo. |
| 2 | Disney's Mickey Mouse | Art | 119.99 | 18.0 | 2658 | 0.0292 | Alta similitud textual en campos principales del catalogo. |
| 3 | NASA Space Shuttle Discovery | Icons | 199.99 | 18.0 | 2354 | 0.0247 | Alta similitud textual en campos principales del catalogo. |
| 4 | Diagon Alley | Harry Potter | 149.99 | 14.0 | 2025 | 0.0083 | Alta similitud textual en campos principales del catalogo. |
| 5 | Death Star Trench Run Diorama | Star Wars | 69.99 | 18.0 | 665 | 0.0079 | Alta similitud textual en campos principales del catalogo. |
| 6 | Dinosaur Fossils | Ideas | 59.99 | 16.0 | 910 | 0.0078 | Alta similitud textual en campos principales del catalogo. |
| 7 | Downtown Diner | Creator Expert | 169.99 | 16.0 | 2480 | 0.007 | Alta similitud textual en campos principales del catalogo. |
| 8 | Eiffel Tower | Advanced models | 199.99 | 16.0 | 3428 | 0.0 | Alta similitud textual en campos principales del catalogo. |
| 9 | Fallingwater | Architecture | 99.99 | 16.0 | 811 | 0.0 | Alta similitud textual en campos principales del catalogo. |
| 10 | The Ice Castle | Disney | 219.99 | 14.0 | 1709 | 0.0322 | Alta similitud textual en campos principales del catalogo. |

## q22 - affordable car set

- Language: en
- Expected intent: Budget vehicle or car
- Detected filters: `{"max_us_retail_price": 80.0}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Fire Car | City | 3.99 |  | 46 | 0.8049 | Coincide con terminos del nombre. |
| 2 | Race Car | Technic | 19.99 | 7.0 | 158 | 0.7048 | Coincide con terminos del nombre. |
| 3 | My First Race Car | Duplo | 4.99 | 1.0 | 6 | 0.6965 | Coincide con terminos del nombre. |
| 4 | Sports Car | Creator | 9.99 |  | 134 | 0.6923 | Coincide con terminos del nombre. |
| 5 | Small Car | City | 4.99 | 5.0 | 43 | 0.736 | Coincide con terminos del nombre. |
| 6 | Mei's Dragon Car | Monkie Kid | 49.99 | 7.0 | 456 | 0.6498 | Coincide con terminos del nombre. |
| 7 | Nurse's Car | Duplo | 9.99 | 1.0 | 10 | 0.6943 | Coincide con terminos del nombre. |
| 8 | Supernatural Race Car | Hidden Side | 29.99 | 7.0 | 244 | 0.6255 | Coincide con terminos del nombre. |
| 9 | Andrea's Car & Stage | Friends | 19.99 | 6.0 | 240 | 0.6159 | Coincide con terminos del nombre. |
| 10 | Race Car Driver | Collectable Minifigures | 2.99 | 5.0 | 7 | 0.6134 | Coincide con terminos del nombre. |

## q23 - harry potter castle

- Language: en
- Expected intent: Harry Potter castle
- Detected filters: `{"theme": "Harry Potter"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Harry Potter Minifigure | Harry Potter | 0.0 |  | 5 | 1.2559 | Coincide con terminos del nombre. |
| 2 | Harry Potter Minifigure Collection | Harry Potter | 0.0 |  | 25 | 1.2387 | Coincide con terminos del nombre. |
| 3 | Harry Potter Advent Calendar | Harry Potter | 39.99 | 7.0 | 274 | 1.1963 | Coincide con terminos del nombre. |
| 4 | Mini Harry Potter Knight Bus | Harry Potter | 0.0 |  | 58 | 1.1753 | Coincide con terminos del nombre. |
| 5 | Hogwarts Castle | Harry Potter | 89.99 | 7.0 | 943 | 1.1543 | Coincide con terminos del nombre. |
| 6 | Hogwarts Castle | Harry Potter | 0.0 |  | 682 | 1.1218 | Coincide con terminos del nombre. |
| 7 | Harry Potter Mosaic | Harry Potter | 0.0 |  | 2308 | 1.2184 | Coincide con terminos del nombre. |
| 8 | Harry Potter: Build Your Own Adventure parts | Harry Potter | 0.0 | 6.0 | 101 | 1.0907 | Coincide con terminos del nombre. |
| 9 | Harry Potter Coca Cola Gift Set | Harry Potter | 0.0 |  | 540 | 1.2103 | Coincide con terminos del nombre. |
| 10 | Harry Potter Advent Calendar | Harry Potter | 39.99 | 7.0 | 305 | 1.1962 | Coincide con terminos del nombre. |

## q24 - train set with minifigures

- Language: en
- Expected intent: Train with minifigures
- Detected filters: `{"theme": "Trains"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Train Cars | Trains | 0.0 |  | 378 | 0.7459 | Coincide con terminos del nombre. |
| 2 | Western Train | Trains | 0.0 |  | 291 | 0.6098 | Coincide con terminos del nombre. |
| 3 | Classic Train | Trains | 0.0 |  | 281 | 0.6989 | Coincide con terminos del nombre. |
| 4 | Train Set with Motor | Trains | 0.0 |  | 369 | 0.6097 | Coincide con terminos del nombre. |
| 5 | 12V Electric Train with 2 Wagons | Trains | 0.0 |  | 151 | 0.4828 | Coincide con terminos del nombre. |
| 6 | Classic Freight Train | Trains | 0.0 |  | 608 | 0.4584 | Coincide con terminos del nombre. |
| 7 | 12V Train Replacement Parts Retailer Pack | Trains | 0.0 |  | 0 | 0.3889 | Coincide con terminos del nombre. |
| 8 | Train Wash | Trains | 0.0 |  | 185 | 0.6851 | Coincide con terminos del nombre. |
| 9 | Mobile Crane (Train Base) | Trains | 0.0 |  | 23 | 0.2667 | Alta similitud textual en campos principales del catalogo. |
| 10 | Train Set without Motor | Trains | 0.0 |  | 147 | 0.5801 | Coincide con terminos del nombre. |

## q25 - architecture landmark for adults

- Language: en
- Expected intent: Architecture landmark adult
- Detected filters: `{"theme": "Architecture"}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Louvre | Architecture | 59.99 | 12.0 | 695 | 1.1634 | Se alinea con el tema o subtema pedido. |
| 2 | Sungnyemun | Architecture | 34.99 | 12.0 | 325 | 1.1517 | Se alinea con el tema o subtema pedido. |
| 3 | Dubai | Architecture | 59.99 | 16.0 | 740 | 0.7558 | Se alinea con el tema o subtema pedido. |
| 4 | Fallingwater | Architecture | 99.99 | 16.0 | 811 | 0.7385 | Se alinea con el tema o subtema pedido. |
| 5 | Studio | Architecture | 159.99 | 16.0 | 1210 | 0.7229 | Se alinea con el tema o subtema pedido. |
| 6 | Seattle Space Needle | Architecture | 19.99 | 10.0 | 57 | 1.0658 | Se alinea con el tema o subtema pedido. |
| 7 | Robie House | Architecture | 199.99 | 16.0 | 2276 | 0.7342 | Se alinea con el tema o subtema pedido. |
| 8 | LEGO House | Architecture | 0.0 |  | 774 | 0.6929 | Se alinea con el tema o subtema pedido. |
| 9 | Arc de Triomphe | Architecture | 39.99 | 12.0 | 386 | 1.0444 | Se alinea con el tema o subtema pedido. |
| 10 | Willis Tower | Architecture | 19.99 | 10.0 | 69 | 1.0408 | Se alinea con el tema o subtema pedido. |

## q26 - beginner lego set

- Language: en
- Expected intent: Beginner or starter set
- Detected filters: `{"difficulty": "beginner", "max_pieces": 149}`

| Rank | Set | Theme | Price | Age | Pieces | Score | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Fire Starter Set | City | 9.99 | 5.0 | 90 | 1.0273 | Coincide con terminos del nombre. |
| 2 | Starter Set | Duplo | 0.0 |  | 23 | 1.027 | Coincide con terminos del nombre. |
| 3 | Starter Set | Ninjago | 19.99 | 6.0 | 62 | 1.0091 | Coincide con terminos del nombre. |
| 4 | Space Starter Set | City | 9.99 | 5.0 | 107 | 0.9673 | Coincide con terminos del nombre. |
| 5 | Train Starter Set | Duplo | 59.99 |  | 64 | 0.9465 | Coincide con terminos del nombre. |
| 6 | Train Starter Set | Duplo | 49.99 |  | 65 | 0.9292 | Coincide con terminos del nombre. |
| 7 | LEGO Soft Starter Set | Dacta | 0.0 |  | 84 | 0.8216 | Coincide con terminos del nombre. |
| 8 | Stack 'n' Learn Starter Set | Primo | 0.0 |  | 6 | 0.8094 | Coincide con terminos del nombre. |
| 9 | Fire Starter Set | City | 9.99 | 5.0 | 92 | 1.027 | Coincide con terminos del nombre. |
| 10 | Multi Model Starter Set | Technic | 0.0 |  | 118 | 0.7931 | Coincide con terminos del nombre. |
