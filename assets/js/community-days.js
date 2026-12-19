/* The WhatsApp bubble's chats for a day or a season (the dates are in community.js); Conf42's own, with the space corgi. One chat per line; m = Monkey, l = Llama, p = Platypus, c = Space Corgi. After a change,
   raise V in community.js. No real people, companies or claims about the group. */
waCommunity("days", {
  "Mondays": [
    ["p:Anyone remember what we did on Friday?", "l:I left myself a note.", "p:What does it say?", "l:\"Fix this on Monday.\"", "m:Which \"this\"? There are nine."],
    ["l:I groomed the backlog on Sunday!", "m:It had twelve tickets before you started.", "l:Now it has 47, and they're all shiny.", "c:Like when I groom. Fur everywhere."],
    ["m:While you were out: one certificate expired.", "l:Only one?", "m:The one everything else trusts.", "p:I'll put the renewal in the calendar!", "m:It was. The calendar's login expired too."],
    ["c:Stand-up! Fifteen minutes, I promise.", "l:Quick one: should we rewrite auth in Rust?", "p:Ooh, let's discuss!", "m:Take it offline.", "c:Done. Follow-up booked: Mondays, one hour."],
    ["l:My password expired while I was off.", "p:Just pick a new one!", "l:I can't reuse any of the last 24.", "c:Easy. Add a 25 on the end.", "m:Security can read this chat, corgi."],
    ["p:My laptop wants to install 63 updates.", "m:Click \"remind me later\".", "c:You've clicked that since March.", "l:Later is a valid release strategy.", "p:Restarting. See you on Wednesday."],
    ["c:I had the best weekend! Nine talks and a comet.", "l:I watched a migration sit at 99%.", "m:Did it finish?", "l:Yes. That was table one of forty."],
    ["l:I came back to 200 alert emails.", "m:Read the last one first.", "l:\"Resolved.\"", "c:See? It fixed itself while you slept.", "p:It resolved because the alerting disk filled up."]
  ],
  "Fridays": [
    ["l:Tiny change, going out now.", "m:It's Friday. It's 16:55.", "l:It's one line of YAML.", "p:There's no such thing as one line of YAML.", "c:I'm putting my helmet on."],
    ["l:Okay, who restarted prod at 17:02?", "m:Define restarted.", "p:Define prod.", "c:Define who.", "l:Ah. A blameless chat."],
    ["p:Plans for the weekend?", "m:Sleep.", "l:Grass.", "c:I was going to say grass!", "p:Touching it or eating it?"],
    ["m:Merge freeze until Monday.", "l:Not even a typo fix in the README?", "m:Any merge rebuilds every image.", "c:And the base images are all :latest.", "l:So my typo fix is also a Python upgrade? Efficient."],
    ["m:Who's on call until Monday?", "p:Not me!", "l:Not me!", "c:I had my camera off. Is it me?", "m:The rota says \"TBD\". TBD has the pager."],
    ["l:Demo time! The new revenue dashboard.", "p:Wow, it loads instantly!", "m:Which database is it reading?", "l:A JSON file I typed this morning.", "c:It's our best quarter ever!"],
    ["c:Is it Friday everywhere yet?", "m:Not on Baker Island. UTC minus 12.", "c:I'll go round once more and check.", "p:A rolling release of Friday. Kiribati was the canary."],
    ["c:Drinks at six! Who's in?", "m:I'll bring the pager.", "l:Leave it at home.", "m:It follows me. It knows the way.", "c:Like a good dog."]
  ],
  "Weekends": [
    ["c:It's Saturday. Why are you online?", "m:Just checking the graphs.", "p:For fun?", "m:They're relaxing. All flat lines.", "c:Flat lines are less relaxing at the vet."],
    ["l:New side project!", "p:A small one?", "l:Twelve microservices. One user.", "m:Who's on call for it?", "l:Me. I'm also the user."],
    ["p:I built a home lab!", "c:What does it run?", "p:A cluster that turns the lights on.", "m:And when the cluster's down?", "p:We sit in the dark and read the logs."],
    ["m:New rule: no laptops until Sunday night.", "l:Fine. I'm on my phone.", "p:I'm SSHed in from the smart fridge.", "c:Is the fridge allowed?", "m:It has more RAM than staging. It's on call."],
    ["c:Anyone up for a movie?", "l:Is it about space?", "c:It's about a dog.", "m:Is it about you?", "c:Loosely."],
    ["p:I spent Saturday on my dotfiles.", "m:Is your shell faster?", "p:It starts in 4 seconds. It was 0.3.", "c:That's slower!", "p:But the prompt has a tiny rocket now."],
    ["l:I'm self-hosting my own email now!", "m:There go all your weekends.", "c:I sent you a test! It's in spam.", "l:My own server thinks I'm spam."],
    ["p:I finally tidied my desk drawer.", "l:What did you find?", "p:Three USB sticks labelled \"backup\".", "c:Backups of what?", "m:Restore one. Find out who you were."]
  ],
  "Christmas, December 1-24": [
    ["m:The festive change freeze starts now.", "l:Even for the tree lights?", "m:Especially the tree lights.", "p:They're already blinking a pattern.", "c:I can read it from orbit. It says 500."],
    ["c:Who put fairy lights on the rack?", "p:They're so festive!", "l:Red and amber. Very on brand.", "m:Those are disk failures."],
    ["l:Santa ships to every house in one night.", "m:No canary? No staged rollout?", "p:He checks his list twice!", "m:That's not testing, that's reading.", "l:Reading it twice is my whole test suite."],
    ["m:Secret Santa names are out!", "l:Who did you get?", "m:That's a secret.", "p:Then we rotate it every 90 days.", "l:Mine's on a sticky note under the keyboard."],
    ["p:Who's on call over Christmas?", "l:I swapped with Monkey.", "m:I swapped with Corgi.", "c:I swapped with Llama!", "p:So the rota is a circular dependency."],
    ["c:I made us an incident advent calendar!", "l:What's behind door one?", "c:The January DNS outage.", "p:And door 24?", "m:Also DNS. Every door is DNS."],
    ["c:I knitted everyone a jumper!", "p:Ooh, what wool?", "c:I thought Llama knew.", "l:It has felt very breezy lately."],
    ["p:Have you got all your presents?", "l:Ordered. Status: in transit.", "c:I've seen your parcel go past four times.", "m:Retry loop. No backoff. Classic."]
  ],
  "Christmas, December 25-28": [
    ["p:Merry Christmas! Status: anything broken?", "m:Only the gravy.", "l:Rolling back to sandwiches.", "c:Drop the gravy. I'll handle it."],
    ["c:Best present ever: a box!", "p:That was my new router's box.", "m:Where's the router?", "c:There was a router in it?", "l:So that's why the house wifi is down."],
    ["m:On call, Christmas Day. Very peaceful.", "c:Don't say the Q word!", "p:Quiet?", "l:Pager's going. Who said it?"]
  ],
  "New Year, December 29 - January 5": [
    ["m:New year, new version of me.", "p:Breaking changes?", "m:Patch release only.", "c:Please keep the cuddles. They're load-bearing."],
    ["c:I saw midnight sixteen times!", "l:Did you celebrate each one?", "c:Yes. I'm so tired.", "m:So did the yearly cron job."],
    ["p:Every test failed this morning.", "l:What changed?", "p:Nothing. The year did.", "m:Someone hardcoded the year in a fixture.", "l:Past me never thought this year would come."],
    ["p:Resolutions, anyone?", "l:Finally write the docs.", "c:That one's been carried over since 2021.", "m:It's not a resolution, it's tech debt.", "p:Tagging it \"good first issue\"."]
  ],
  "Valentine's Day, February 14": [
    ["l:Valentine's poem! Roses are red.", "p:Violets are blue.", "m:The build is red too.", "c:And I still love you."],
    ["c:Will you pair with me today, Llama?", "l:Is this a commitment?", "c:A signed one, even!", "p:Aww. Merge them.", "m:No force-pushing on the first date."]
  ],
  "Easter, Good Friday to Easter Monday": [
    ["p:Easter egg hunt, team!", "m:In the garden?", "p:In the codebase.", "c:Found one! A comment that just says \"lol\".", "m:That's not an egg, that's a confession."],
    ["l:Who ate all the chocolate eggs?", "m:Blameless postmortem, please.", "c:Not me. I'm not allowed chocolate.", "p:Contributing factor: eggs in a public bucket."],
    ["m:Messages are multiplying in the queue.", "l:Like rabbits?", "m:Exactly like rabbits. 40,000 since Thursday.", "c:Can I chase them?", "p:Please. The consumers are on holiday."]
  ],
  "UK bank holiday weekends in May and August": [
    ["l:Bank holiday! What's the forecast?", "m:Rain.", "c:From up here it's one big cloud.", "p:Perfect. Barbecue at two."],
    ["p:The billing job failed. Who knows it?", "m:One person. Back on Tuesday.", "l:Is it documented?", "m:In their head. Which is in Cornwall.", "c:I can see Cornwall! Shall I bark?", "l:Only if barking is in the runbook."],
    ["l:Why didn't the payroll job run today?", "p:It skips bank holidays!", "c:How does it know which days?", "m:A hardcoded list. Last updated 2019."]
  ],
  "Europe, May 1 (from April 29)": [
    ["m:Half the team's off for May Day.", "l:Which half?", "m:The half with the deploy keys.", "c:So today we just... watch?", "p:A whole day of read-only. Bliss."],
    ["c:Happy Workers' Day!", "p:I gave the background workers the day off!", "l:Wholesome.", "m:So that's why 9,000 jobs are queued."]
  ],
  "Europe, all of August": [
    ["l:I emailed eleven people about one bug.", "p:Any replies?", "l:Eleven out-of-offices.", "m:And they're replying to each other's.", "c:Two days in, still going. It's lovely."],
    ["p:Hello? Is anyone in the office at all?", "m:It's August in Europe.", "c:I can see them. They're all at the lake.", "l:So can I merge without a review?", "m:No. That's how September starts."],
    ["m:Traffic's down 40% this week.", "l:Did we break something?", "p:It's August. Europe's at the seaside.", "c:Our graphs have a tan line."]
  ],
  "Summer holidays, July and August (UK, Europe, US)": [
    ["m:I'm off. Out-of-office is on.", "l:You've approved three PRs since.", "m:Small ones.", "c:One was Llama's database migration.", "m:It looked small from the beach."],
    ["p:Beach bag: towel, hat, laptop.", "m:Leave one at home.", "p:Fine. No hat.", "l:Sunburnt scalp, zero downtime."],
    ["l:Coding outside today!", "p:How's it going?", "l:The laptop throttled to 400 MHz.", "m:It's on summer hours too.", "p:Put it in the river. Works for me."],
    ["c:Who's watching the house?", "m:The monitoring.", "c:Who's watching the monitoring?", "m:A second monitoring.", "l:And me. From the beach. On 1% battery."],
    ["p:Big question: best ice cream flavour?", "l:Hay.", "m:Banana.", "c:Whichever one gets dropped."]
  ],
  "US, Fourth of July (July 2-4)": [
    ["l:Who's on the grill?", "p:Me!", "m:Is it stable?", "p:Holding at 400 degrees.", "c:I'm monitoring it. From very close."],
    ["p:Barbecue invite sent for 7/4!", "m:My calendar put it in April.", "l:Locales. Use ISO dates like a grown-up.", "c:I went in April. Nobody came. I ate it all."],
    ["l:Today I declare independence from the monolith!", "m:You still share its database.", "c:So, not very independent?", "p:More of a colony with its own flag."]
  ],
  "US, Labor Day weekend": [
    ["c:Labor Day road trip?", "p:I'll drive! I've got directions from the wiki.", "m:Last edited 2017. That bridge is gone.", "p:It just says \"TODO: bridge\".", "l:Close enough. We'll jump it."],
    ["m:Final cookout of the summer, folks.", "p:Deprecated already?", "c:I'll support the leftovers.", "l:Leftovers are long-term support."]
  ],
  "Halloween, October 25-31": [
    ["p:Costume check! What's everyone going as?", "c:A cat. Tell no one.", "l:A legacy system!", "m:Terrifying. Nobody knows who wrote you.", "l:Not even me. Boo."],
    ["m:There are zombies in the process table.", "l:Kill them!", "m:Can't. They're already dead.", "p:Then where are their parents?", "c:I'll adopt them. I have a big garden."],
    ["m:Something's moaning in the server room.", "l:A ghost?", "m:A server nobody owns. Uptime 2,000 days.", "c:Can we keep it?", "p:Don't feed it after midnight."],
    ["l:Spooky: a commit last night from someone who left in 2019.", "m:Their CI token never got revoked.", "c:So they're a ghost? A friendly one?", "p:Very. It fixed a flaky test and left."],
    ["p:I carved a pumpkin!", "c:Is it a face?", "p:It's the 3am dashboard.", "m:Take it away. I can hear it paging."]
  ],
  "UK, Bonfire Night (November 5)": [
    ["m:Remember, remember the fifth...", "l:...to renew the certificate?", "m:Of November.", "c:Loud bangs tonight. Under the blanket, all.", "p:The certificate does expire tonight, though."],
    ["l:Fireworks everywhere tonight!", "p:Ooh.", "m:Aah. Sorry, that was the error-rate graph.", "c:From up here they're all tiny. Both of them."]
  ],
  "US, Thanksgiving week": [
    ["m:How's the turkey looking?", "p:It's 90% done.", "l:It was 90% an hour ago.", "c:I can wait. I can wait. I cannot wait."],
    ["l:Thankful round! What's yours?", "m:Backups.", "p:Tested backups.", "c:You lot.", "m:Stop it. I'm on call, I can't cry."],
    ["p:Headcount for dinner, please!", "l:Twelve.", "c:I told the pack!", "m:Forty. Autoscale the gravy."]
  ],
  "Black Friday to Cyber Monday": [
    ["l:I load-tested the shop for the big sale!", "m:With how many users?", "l:Ten. Very determined ones.", "p:So each one has to try 4,000 times harder."],
    ["c:Everything is half price!", "l:What did you get?", "c:Half a sofa.", "p:Eventually consistent sofa."],
    ["m:Checkout's at 9,000 orders a minute.", "p:Good thing I pre-warmed the cluster!", "m:You pre-warmed staging.", "l:Staging's having a lovely Black Friday.", "c:Should someone tell it nobody's coming?"]
  ]
});
