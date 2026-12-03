# All 100 channels

Every channel here is an original name and brand in a popular genre. None copies an existing channel.
Each one has its own folder with:

- `CHANNEL.md`: what to type into YouTube when you create it (name, handle, description, keywords, branding,
  playlists, upload defaults), how to connect it to ytauto, and its first videos or video topics.
- `ytauto-channel.json`: its ytauto config. Copy it to `config/channels/<name>.json`.
- `scripts/` (channels 1–10 only): three ready-to-post videos.
- `branding/`: `logo.png` (800×800), `banner.png` (2560×1440) and `watermark.png` (150×150), ready to upload.

**Names were checked on YouTube on 2026-12-03:** for every channel, no handle and no channel title matched.
67 of the first-choice names were already taken and were replaced; the old→new list is in
[_generator/renames_final.tsv](_generator/renames_final.tsv). Someone can still take a name before you do, so
create the channels soon. To check again: `python3 _generator/check_names.py names.tsv` (lines of `Name<TAB>Handle`).

88 channels are made automatically by ytauto (text slides + voice). 12 need real footage (dance, cooking,
fitness, gameplay, stand-up sets): you film them and upload with `bin/ytauto upload`.

## Before you start: read this

- **Going slowly is safer.** YouTube's spam policy covers many channels from one person posting repetitive,
  automated content. It can terminate them, and a terminated channel can take your other channels on the same
  account with it. Start with about 10 channels. Make sure each has a real audience and is reviewed by you, then add more.
- **No reused footage.** Do not use match highlights, film clips, songs or other channels' videos. That brings
  copyright strikes, and 3 strikes delete a channel. Cricket and movie channels here are facts, history and explainers only.
- **Google limits.** One Google account can own up to 100 channels, but Google may slow down or verify
  bulk creation. Google Cloud also limits how many projects one account can create (often around 10–30). Request more under
  *IAM & Admin → Quotas*, or share one project between a few low-volume channels: each project allows about 6 uploads a day.
- **Review scripts** with `bin/ytauto script <name>` before a channel runs unattended. Kids channels (marked made for
  kids) must stay that way.
- **Channels 1–10 are set up** in `config/channels/`, with a week of scripts each. See [FIRST_10.md](FIRST_10.md).
  Channels whose scripts Claude writes need `ANTHROPIC_API_KEY` in `.env`.

## Order of work

1. Create the channels on YouTube (sections 1–6 of each `CHANNEL.md`). Check each handle is free; alternatives are listed.
2. Make the profile pictures and banners.
3. One Google Cloud project per channel → `~/.config/ytauto/secrets/<name>.json` (`bin/ytauto doctor` shows the path).
   Each project gets its own quota of about 6 uploads a day.
4. Copy the configs, sign in each channel, run `bin/ytauto doctor`.

## Channels

### Facts, science & learning

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 1 | [Fact Phuljhadi](001-fact-phuljhadi/CHANNEL.md) | @FactPhuljhadi | English | ytauto | daily 8:00 AM |
| 2 | [Cosmo Kettle](002-cosmo-kettle/CHANNEL.md) | @CosmoKettle | English | ytauto | daily 10:00 AM |
| 3 | [Plain Pixel Tech](003-plain-pixel-tech/CHANNEL.md) | @PlainPixelTech | English | ytauto | daily 12:00 PM |
| 4 | [AI Chai Adda](004-ai-chai-adda/CHANNEL.md) | @AIChaiAdda | English | ytauto | daily 2:00 PM |
| 5 | [Sunrise Sutra](005-sunrise-sutra/CHANNEL.md) | @SunriseSutra | English | ytauto | daily 6:30 AM |
| 6 | [Chronicle Chai](006-chronicle-chai/CHANNEL.md) | @ChronicleChai | English | ytauto | daily 4:00 PM |
| 7 | [Pebble Pals Learning](007-pebble-pals-learning/CHANNEL.md) | @PebblePalsLearning | English | ytauto | daily 5:00 PM |
| 8 | [Jungle Jharokha](008-jungle-jharokha/CHANNEL.md) | @JungleJharokha | English | ytauto | daily 6:00 PM |
| 9 | [Sochne Wali Science](009-sochne-wali-science/CHANNEL.md) | @SochneWaliScience | English | ytauto | daily 8:00 PM |
| 10 | [Riddle Rickshaw](010-riddle-rickshaw/CHANNEL.md) | @RiddleRickshaw | English | ytauto | daily 9:00 PM |

### Office comedy & career

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 11 | [Cabin Ki Gupshup](011-cabin-ki-gupshup/CHANNEL.md) | @CabinKiGupshup | Hinglish | ytauto | daily 7:00 AM |
| 12 | [Boss Vs Banda](012-boss-vs-banda/CHANNEL.md) | @BossVsBanda | Hinglish | ytauto | daily 8:30 AM |
| 13 | [Career Ki Chaabi](013-career-ki-chaabi/CHANNEL.md) | @CareerKiChaabi | Hinglish | ytauto | daily 10:00 AM |
| 14 | [Monday Wali Feeling](014-monday-wali-feeling/CHANNEL.md) | @MondayWaliFeeling | Hinglish | ytauto | daily 11:30 AM |
| 15 | [Interview Ki Taiyari](015-interview-ki-taiyari/CHANNEL.md) | @InterviewKiTaiyari | Hinglish | ytauto | daily 1:00 PM |
| 16 | [Chai Break Kahaniyan](016-chai-break-kahaniyan/CHANNEL.md) | @ChaiBreakKahaniyan | Hinglish | ytauto | daily 2:30 PM |
| 17 | [Appraisal Season](017-appraisal-season/CHANNEL.md) | @AppraisalSeason | Hinglish | ytauto | daily 4:00 PM |
| 18 | [Laptop Aur Lungi](018-laptop-aur-lungi/CHANNEL.md) | @LaptopAurLungi | Hinglish | ytauto | daily 5:30 PM |

### Cricket

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 19 | [Cricket Records Daily](019-cricket-records-daily/CHANNEL.md) | @CricketRecordsDaily | English | ytauto | daily 7:00 PM |
| 20 | [Cricket Rules Explained](020-cricket-rules-explained/CHANNEL.md) | @CricketRulesExplained | English | ytauto | daily 8:00 PM |
| 21 | [Pavilion Ki Kahani](021-pavilion-ki-kahani/CHANNEL.md) | @PavilionKiKahani | Hinglish | ytauto | daily 9:00 PM |
| 22 | [Howzat Quiz](022-howzat-quiz/CHANNEL.md) | @HowzatQuiz | English | ytauto | daily 10:00 PM |
| 23 | [Ek Tappa Out](023-ek-tappa-out/CHANNEL.md) | @EkTappaOut | Hinglish | ytauto | daily 7:00 AM |
| 24 | [Bowling Basics](024-bowling-basics/CHANNEL.md) | @BowlingBasics | English | ytauto | daily 8:30 AM |
| 25 | [Batting Tips Daily](025-batting-tips-daily/CHANNEL.md) | @BattingTipsDaily | English | ytauto | daily 10:00 AM |
| 26 | [Women's Cricket Facts](026-womens-cricket-facts/CHANNEL.md) | @WomensCricketFacts | English | ytauto | daily 11:30 AM |
| 27 | [Cricket Stats Nerd](027-cricket-stats-nerd/CHANNEL.md) | @CricketStatsNerd | English | ytauto | daily 1:00 PM |
| 28 | [Final Over Rewind](028-final-over-rewind/CHANNEL.md) | @FinalOverRewind | English | ytauto | daily 2:30 PM |

### Movies & cinema

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 29 | [Bollywood Trivia Daily](029-bollywood-trivia-daily/CHANNEL.md) | @BollywoodTriviaDaily | Hinglish | ytauto | daily 4:00 PM |
| 30 | [Reel Ke Peeche](030-reel-ke-peeche/CHANNEL.md) | @ReelKePeeche | English | ytauto | daily 5:30 PM |
| 31 | [Dakshin Reel Facts](031-dakshin-reel-facts/CHANNEL.md) | @DakshinReelFacts | English | ytauto | daily 7:00 PM |
| 32 | [Sepia Cinema Club](032-sepia-cinema-club/CHANNEL.md) | @SepiaCinemaClub | English | ytauto | daily 8:00 PM |
| 33 | [Film School in 60](033-film-school-in-60/CHANNEL.md) | @FilmSchoolIn60 | English | ytauto | daily 9:00 PM |
| 34 | [Inkwell Animation Facts](034-inkwell-animation-facts/CHANNEL.md) | @InkwellAnimationFacts | English | ytauto | daily 10:00 PM |
| 35 | [Popcorn Paheli](035-popcorn-paheli/CHANNEL.md) | @PopcornPaheli | English | ytauto | daily 7:00 AM |
| 36 | [Popcorn Plan Aaj](036-popcorn-plan-aaj/CHANNEL.md) | @PopcornPlanAaj | Hinglish | ytauto | daily 8:30 AM |
| 37 | [Cinema Ka Itihaas](037-cinema-ka-itihaas/CHANNEL.md) | @CinemaKaItihaas | Hinglish | ytauto | daily 10:00 AM |

### Dance

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 38 | [Dance Steps Daily](038-dance-steps-daily/CHANNEL.md) | @DanceStepsDaily | English | you film | weekly |
| 39 | [Filmi Footwork](039-filmi-footwork/CHANNEL.md) | @FilmiFootwork | English | you film | weekly |
| 40 | [Classical Dance Stories](040-classical-dance-stories/CHANNEL.md) | @ClassicalDanceStories | English | ytauto | daily 2:30 PM |
| 41 | [Ghar Pe Groove Fit](041-ghar-pe-groove-fit/CHANNEL.md) | @GharPeGrooveFit | English | you film | weekly |
| 42 | [Dance History Minute](042-dance-history-minute/CHANNEL.md) | @DanceHistoryMinute | English | ytauto | daily 5:30 PM |
| 43 | [Jumpy Jelly Dance](043-jumpy-jelly-dance/CHANNEL.md) | @JumpyJellyDance | English | you film | weekly |
| 44 | [Hip Hop Basics](044-hip-hop-basics/CHANNEL.md) | @HipHopBasics | English | you film | weekly |
| 45 | [Mehendi Night Moves](045-mehendi-night-moves/CHANNEL.md) | @MehendiNightMoves | English | you film | weekly |

### Stand-up & comedy

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 46 | [Hasgulla Jokes](046-hasgulla-jokes/CHANNEL.md) | @HasgullaJokes | Hinglish | ytauto | daily 10:00 PM |
| 47 | [Pun Pakora](047-pun-pakora/CHANNEL.md) | @PunPakora | English | ytauto | daily 7:00 AM |
| 48 | [Gharwale Comedy](048-gharwale-comedy/CHANNEL.md) | @GharwaleComedy | Hinglish | ytauto | daily 8:30 AM |
| 49 | [School Wale Din](049-school-wale-din/CHANNEL.md) | @SchoolWaleDin | Hinglish | ytauto | daily 10:00 AM |
| 50 | [Comedy Writing Tips](050-comedy-writing-tips/CHANNEL.md) | @ComedyWritingTips | English | ytauto | daily 11:30 AM |
| 51 | [Saaf Comedy Club](051-saaf-comedy-club/CHANNEL.md) | @SaafComedyClub | English | ytauto | daily 1:00 PM |
| 52 | [Tukbandi Tamasha](052-tukbandi-tamasha/CHANNEL.md) | @TukbandiTamasha | Hinglish | ytauto | daily 2:30 PM |
| 53 | [Stage Fright Diaries](053-stage-fright-diaries/CHANNEL.md) | @StageFrightDiaries | English | you film | weekly |

### Cooking & food

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 54 | [Jhatpat Rasoi Ghar](054-jhatpat-rasoi-ghar/CHANNEL.md) | @JhatpatRasoiGhar | English | you film | weekly |
| 55 | [Kitchen Jugaad Ghar](055-kitchen-jugaad-ghar/CHANNEL.md) | @KitchenJugaadGhar | English | ytauto | daily 7:00 PM |
| 56 | [Thali Trivia](056-thali-trivia/CHANNEL.md) | @ThaliTrivia | English | ytauto | daily 8:00 PM |
| 57 | [Healthy Tiffin Ideas](057-healthy-tiffin-ideas/CHANNEL.md) | @HealthyTiffinIdeas | English | you film | weekly |
| 58 | [Nukkad Food Kisse](058-nukkad-food-kisse/CHANNEL.md) | @NukkadFoodKisse | English | ytauto | daily 10:00 PM |
| 59 | [Chai Lovers Club](059-chai-lovers-club/CHANNEL.md) | @ChaiLoversClub | English | ytauto | daily 7:00 AM |

### Money

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 60 | [Rupaya Ruler](060-rupaya-ruler/CHANNEL.md) | @RupayaRuler | Hinglish | ytauto | daily 8:30 AM |
| 61 | [Kharcha Control](061-kharcha-control/CHANNEL.md) | @KharchaControl | English | ytauto | daily 10:00 AM |
| 62 | [Tax Basics India](062-tax-basics-india/CHANNEL.md) | @TaxBasicsIndia | English | ytauto | daily 11:30 AM |
| 63 | [Scam Ka Scanner](063-scam-ka-scanner/CHANNEL.md) | @ScamKaScanner | English | ytauto | daily 1:00 PM |
| 64 | [Business History Minute](064-business-history-minute/CHANNEL.md) | @BusinessHistoryMinute | English | ytauto | daily 2:30 PM |

### Health & fitness

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 65 | [Five Rep Fitness](065-five-rep-fitness/CHANNEL.md) | @FiveRepFitness | English | you film | weekly |
| 66 | [Asana Aangan](066-asana-aangan/CHANNEL.md) | @AsanaAangan | English | you film | weekly |
| 67 | [Habit Haldi](067-habit-haldi/CHANNEL.md) | @HabitHaldi | English | ytauto | daily 7:00 PM |
| 68 | [Thali Truths](068-thali-truths/CHANNEL.md) | @ThaliTruths | English | ytauto | daily 8:00 PM |
| 69 | [Neend Nagri](069-neend-nagri/CHANNEL.md) | @NeendNagri | English | ytauto | daily 9:00 PM |

### Travel

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 70 | [India Travel Facts](070-india-travel-facts/CHANNEL.md) | @IndiaTravelFacts | English | ytauto | daily 10:00 PM |
| 71 | [Gumnaam Jagah](071-gumnaam-jagah/CHANNEL.md) | @GumnaamJagah | English | ytauto | daily 7:00 AM |
| 72 | [Ajooba Minute](072-ajooba-minute/CHANNEL.md) | @AjoobaMinute | English | ytauto | daily 8:30 AM |
| 73 | [Backpack Bachat](073-backpack-bachat/CHANNEL.md) | @BackpackBachat | English | ytauto | daily 10:00 AM |
| 74 | [Train Journeys India](074-train-journeys-india/CHANNEL.md) | @TrainJourneysIndia | English | ytauto | daily 11:30 AM |

### Gaming

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 75 | [Thumb Warrior Tips](075-thumb-warrior-tips/CHANNEL.md) | @ThumbWarriorTips | English | you film | weekly |
| 76 | [Joypad Jalebi](076-joypad-jalebi/CHANNEL.md) | @JoypadJalebi | English | ytauto | daily 2:30 PM |
| 77 | [Cartridge Kahaniyan](077-cartridge-kahaniyan/CHANNEL.md) | @CartridgeKahaniyan | English | ytauto | daily 4:00 PM |
| 78 | [Desk Battlestation Desi](078-desk-battlestation-desi/CHANNEL.md) | @DeskBattlestationDesi | English | ytauto | daily 5:30 PM |

### Study & GK

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 79 | [GK Ka Gola](079-gk-ka-gola/CHANNEL.md) | @GKKaGola | Hinglish | ytauto | daily 7:00 PM |
| 80 | [Exam Tips Daily](080-exam-tips-daily/CHANNEL.md) | @ExamTipsDaily | English | ytauto | daily 8:00 PM |
| 81 | [Hisaab Hacks](081-hisaab-hacks/CHANNEL.md) | @HisaabHacks | English | ytauto | daily 9:00 PM |
| 82 | [Why Wala Science](082-why-wala-science/CHANNEL.md) | @WhyWalaScience | English | ytauto | daily 10:00 PM |
| 83 | [Constitution Basics](083-constitution-basics/CHANNEL.md) | @ConstitutionBasics | English | ytauto | daily 7:00 AM |
| 84 | [Naksha Nugget](084-naksha-nugget/CHANNEL.md) | @NakshaNugget | English | ytauto | daily 8:30 AM |

### Learn English

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 85 | [English Ki Chai](085-english-ki-chai/CHANNEL.md) | @EnglishKiChai | Hinglish | ytauto | daily 10:00 AM |
| 86 | [Vocab Vitamin](086-vocab-vitamin/CHANNEL.md) | @VocabVitamin | English | ytauto | daily 11:30 AM |
| 87 | [Grammar in 60](087-grammar-in-60/CHANNEL.md) | @GrammarIn60 | English | ytauto | daily 1:00 PM |
| 88 | [Phrase Pitara](088-phrase-pitara/CHANNEL.md) | @PhrasePitara | English | ytauto | daily 2:30 PM |

### Stories & kahaniyan

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 89 | [Chhoti Kahani Potli](089-chhoti-kahani-potli/CHANNEL.md) | @ChhotiKahaniPotli | Hinglish | ytauto | daily 4:00 PM |
| 90 | [Purani Kahaniyan](090-purani-kahaniyan/CHANNEL.md) | @PuraniKahaniyan | Hinglish | ytauto | daily 5:30 PM |
| 91 | [Darbar Ke Kisse](091-darbar-ke-kisse/CHANNEL.md) | @DarbarKeKisse | Hinglish | ytauto | daily 7:00 PM |
| 92 | [Umeed Ki Potli](092-umeed-ki-potli/CHANNEL.md) | @UmeedKiPotli | Hinglish | ytauto | daily 8:00 PM |
| 93 | [Raaz Ki Potli](093-raaz-ki-potli/CHANNEL.md) | @RaazKiPotli | Hinglish | ytauto | daily 9:00 PM |

### Culture & festivals

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 94 | [Kathamrit Shorts](094-kathamrit-shorts/CHANNEL.md) | @KathamritShorts | Hinglish | ytauto | daily 10:00 PM |
| 95 | [Gopuram Gyaan](095-gopuram-gyaan/CHANNEL.md) | @GopuramGyaan | English | ytauto | daily 7:00 AM |
| 96 | [Festival Facts India](096-festival-facts-india/CHANNEL.md) | @FestivalFactsIndia | English | ytauto | daily 8:30 AM |

### Mysteries & myths

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 97 | [Mystery Ka Minute](097-mystery-ka-minute/CHANNEL.md) | @MysteryKaMinute | English | ytauto | daily 10:00 AM |
| 98 | [Strange Places Earth](098-strange-places-earth/CHANNEL.md) | @StrangePlacesEarth | English | ytauto | daily 11:30 AM |
| 99 | [Asli Ya Nakli Facts](099-asli-ya-nakli-facts/CHANNEL.md) | @AsliYaNakliFacts | English | ytauto | daily 1:00 PM |

### Cars

| # | Channel | Handle | Language | Videos made by | Posts |
|---|---|---|---|---|---|
| 100 | [Gearbox Gupshup](100-gearbox-gupshup/CHANNEL.md) | @GearboxGupshup | English | ytauto | daily 2:30 PM |
