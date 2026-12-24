"""
SAKEC Second Year (SY) Engineering — Entrepreneurship Development Laboratory
Complete 10-Module Curriculum, Theory, Real-World Cases, Gamified Hands-On Labs,
Scenario MCQs, Reflection Prompts & Entrepreneurial Mindset SJTs.

Aligned with NISP 2019, NEP 2020, EntreComp, and Sarasvathy's Effectuation.
Shah & Anchor Kutchhi Engineering College, Mumbai — Developed by Dr. Rohan Borgalli.
"""

SAKEC_DEPARTMENTS = [
    "Computer Engineering (COMPS)",
    "Information Technology (IT)",
    "Electronics & Telecommunication (EXTC)",
    "Artificial Intelligence & Data Science (AI&DS)",
    "Electronics & Computer Science (ECS)",
    "Cyber Security (CYSE)",
    "Electronics Engineering (VLSI Design & Tech)",
    "Electronics & Comm. (Adv. Comm. Technology)",
]

MINDSET_TRAITS = [
    {"key": "opportunity", "label": "Opportunity Recognition"},
    {"key": "effectuation", "label": "Effectual Action"},
    {"key": "empathy", "label": "Customer Empathy"},
    {"key": "risk", "label": "Risk Calibration"},
    {"key": "resilience", "label": "Resilience & Grit"},
    {"key": "networking", "label": "Proactive Networking"},
]

MODULES = [
    {
        "id": 1,
        "code": "M01",
        "title": "Entrepreneurial Mindset & Effectuation",
        "subtitle": "Shift from waiting for perfect plans to taking effectual action with what you already have",
        "badge": "Effectuator Initiate",
        "xp_reward": 150,
        "trait": "effectuation",
        "policy_anchor": "EntreComp + Sarasvathy's Effectuation",
        "theory": [
            {
                "heading": "What Is an Entrepreneurial Mindset?",
                "body": "Entrepreneurship is not limited to registering a company—under the European EntreComp framework, it is the capability to act upon opportunities and transform ideas into financial, cultural, or social value for others. For Second Year (SY) engineering students, developing an entrepreneurial mindset means shifting from a passive 'syllabus-taker' attitude to an active 'problem-solver' mindset that spots everyday inefficiencies and builds practical solutions."
            },
            {
                "heading": "Causation vs. Effectuation (Saras Sarasvathy)",
                "body": "Traditional management teaches Causation: start with a fixed goal, write a 40-page business plan, raise large funding, and predict the future. In a study of 27 expert founders, Prof. Saras Sarasvathy discovered they actually use Effectuation under uncertainty: start with your existing means (Who you are, What you know, Who you know), cap your downside using Affordable Loss, invite early partners (Crazy Quilt), turn surprises into opportunities (Lemonade), and focus on what you can control (Pilot-in-the-Plane)."
            },
            {
                "heading": "The 5 Effectuation Principles for Engineering Students",
                "body": "1) Bird-in-Hand: Use your current coding, electronics, or design skills today rather than waiting until final year. 2) Affordable Loss: Risk only what you can afford to lose (e.g., INR 1,500 and two weekends for a test prototype). 3) Crazy Quilt: Team up across SAKEC branches (hardware + software + design). 4) Lemonade: Treat a broken demo or rejected feature as free market intelligence. 5) Pilot-in-the-Plane: Control your next user experiment instead of trying to forecast 5-year market shares."
            }
        ],
        "real_world_examples": [
            {
                "title": "Zoho (Sridhar Vembu) — Bird-in-Hand & Affordable Loss",
                "story": "Instead of chasing Silicon Valley VC money with a risky burn rate, Zoho bootstrapped from Chennai using its own engineering talent and early software revenue—growing into a profitable global SaaS leader."
            },
            {
                "title": "Ather Energy (Tarun Mehta & Swapnil Jain) — Starting in College Labs",
                "story": "Began as an undergraduate engineering battery project at IIT Madras. They didn't wait for a factory; they built early battery packs in campus labs, gathered rider feedback, and partnered with early believers."
            }
        ],
        "gamified_lab": {
            "type": "means_builder",
            "title": "Game: Bird-in-Hand Venture Deck Builder",
            "instructions": "Build your personal Effectuation Card by mapping your current engineering skills, campus resources, and affordable loss cap to unlock +50 Bonus XP.",
            "fields": [
                {"key": "who_i_am", "label": "Who I Am (Strengths, Curiosity & Interests)", "placeholder": "e.g., Curious about embedded systems, enjoy debugging hardware and UI design"},
                {"key": "what_i_know", "label": "What I Know (SY Technical & Domain Skills)", "placeholder": "e.g., Python, C, Arduino/ESP32, basic Figma, Excel"},
                {"key": "who_i_know", "label": "Who I Know (Campus Peers, Faculty, Local Businesses)", "placeholder": "e.g., EXTC lab seniors, local Chembur pharmacy owner, SAKEC TBI mentors"},
                {"key": "affordable_loss", "label": "My Affordable Loss Cap (Time & INR Budget for a 14-day Experiment)", "placeholder": "e.g., 8 hours/week and INR 1,000 max"}
            ]
        },
        "mcqs": [
            {
                "q": "An SY engineering student wants to build a smart canteen queue app. Using Sarasvathy's 'Bird-in-Hand' principle, what should they do FIRST?",
                "options": [
                    "Wait until Final Year after learning advanced cloud DevOps and raising seed funding",
                    "Start immediately using their current Python/HTML skills and test a simple prototype at the SAKEC canteen",
                    "Write a 50-page 5-year financial forecast before talking to anyone",
                    "Hire an external software agency for INR 2 Lakh"
                ],
                "answer": 1,
                "explanation": "Bird-in-Hand means starting immediately with your existing skills, knowledge, and network rather than waiting for ideal resources."
            },
            {
                "q": "Which scenario best demonstrates the 'Affordable Loss' principle?",
                "options": [
                    "Taking a high-interest personal loan because a spreadsheet predicts INR 50 Lakh profit",
                    "Deciding you are willing to spend INR 1,200 and two weekends to test whether 20 students actually use a prototype",
                    "Refusing to build anything unless a guaranteed investor signs a cheque",
                    "Spending 6 months perfecting features before showing users"
                ],
                "answer": 1,
                "explanation": "Affordable Loss caps your downside upfront to what you can comfortably lose while learning fast."
            },
            {
                "q": "During a demo, users ignore your main feature but love a small automated reminder you built as a side utility. Applying the 'Lemonade' principle means:",
                "options": [
                    "Abandoning the project because the original plan failed",
                    "Forcing users to use the original feature through a longer tutorial",
                    "Treating the surprise feedback as a new opportunity and pivoting toward the reminder utility",
                    "Hiding the feedback from your mentor"
                ],
                "answer": 2,
                "explanation": "The Lemonade principle leverages unexpected surprises and pivots them into new value."
            },
            {
                "q": "When is Causal (plan-first) logic LESS effective than Effectual logic?",
                "options": [
                    "When operating a mature, predictable franchise with 20 years of sales history",
                    "When launching a brand-new student innovation in an uncertain market with unproven demand",
                    "When calculating exact GST tax rates on existing invoices",
                    "When scheduling routine college exam timetables"
                ],
                "answer": 1,
                "explanation": "Effectuation outperforms causation under high uncertainty where historical market data does not yet exist."
            }
        ],
        "reflection_prompt": "Describe one real problem you noticed on campus or during your daily Mumbai commute this week. Apply 'Bird-in-Hand' and 'Affordable Loss' (What happened? So what does it mean using your SY skills? Now what concrete 7-day low-cost test can you run?).",
        "sjt": {
            "scenario": "You and two SY classmates want to solve hostel/PG laundry delays. One teammate says, 'Let's spend 3 months writing a detailed 5-year business plan and wait for a ₹5 Lakh grant before talking to any laundry vendor.'",
            "options": [
                "Agree and spend the whole semester writing a polished 5-year forecast first.",
                "Cap your affordable loss at ₹500, interview 10 students and 2 local Chembur laundry shops this week, and run a WhatsApp manual pilot.",
                "Quit the team immediately because you don't have ₹5 Lakh yet.",
                "Build a complex native mobile app in secret for 4 months before showing any student."
            ],
            "best": 1,
            "worst": 2,
            "explanation": "Running a zero-code/WhatsApp pilot within affordable loss tests real demand immediately; quitting for lack of capital shows a fixed, non-effectual mindset."
        }
    },
    {
        "id": 2,
        "code": "M02",
        "title": "Indian Startup Ecosystem & Failure Literacy",
        "subtitle": "Navigate NISP 2019, Startup India, MSInS, Incubators, and learn why startups actually fail",
        "badge": "Ecosystem Navigator",
        "xp_reward": 150,
        "trait": "resilience",
        "policy_anchor": "NISP 2019 Sec. 8 + Startup India / MSInS",
        "theory": [
            {
                "heading": "India's Campus-to-Startup Support Architecture",
                "body": "India is the world's third-largest startup ecosystem, backed by structured student support: MoE's Innovation Cell (MIC), Institution's Innovation Councils (IIC), National Innovation and Startup Policy (NISP 2019), DPIIT Startup India, DST NIDHI-PRAYAS, and state bodies like Maharashtra State Innovation Society (MSInS). Campus Technology Business Incubators (like SAKEC TBI) bridge the gap between a classroom lab project and a registered company."
            },
            {
                "heading": "NISP 2019: Student Rights & Failure Tolerance",
                "body": "NISP 2019 explicitly mandates that engineering institutes build a culture that 'tolerates and encourages failures' so students experiment without fear of stigma. It also enables academic flexibility, pre-incubation support, mentorship, and transparent IPR ownership for student innovators."
            },
            {
                "heading": "Failure Literacy: Top Reasons Early Startups Fail",
                "body": "Global and Indian startup post-mortems consistently show the top failure causes are: (1) No Market Need (building a solution nobody pays for — ~35-42%), (2) Running out of cash / broken unit economics (~29-38%), (3) Team / co-founder misalignment (~23%), and (4) Getting outcompeted or ignoring regulatory/operational friction. Studying failures early saves founders years of wasted effort."
            }
        ],
        "real_world_examples": [
            {
                "title": "TinyOwl (Mumbai Food-Tech Autopsy) — Premature Scaling",
                "story": "Founded by IIT Bombay alumni in Mumbai, TinyOwl raised over $20M rapidly but burned cash on deep discounts and rapid multi-city expansion before fixing unit economics—leading to layoffs and shutdown."
            },
            {
                "title": "Zerodha (Nithin & Nikhil Kamath) — Ecosystem Timing & Zero-Burn Discipline",
                "story": "Built profitable retail broking infrastructure in India without external VC dilution by focusing relentlessly on user pain (high brokerage fees) and clean product reliability."
            }
        ],
        "gamified_lab": {
            "type": "autopsy_detective",
            "title": "Game: Startup Autopsy Detective",
            "instructions": "Investigate a real Indian startup failure case (or a local business that shut down near you) and log the primary failure cause and the preventative lesson.",
            "fields": [
                {"key": "startup_name", "label": "Failed Startup / Local Business Investigated", "placeholder": "e.g., TinyOwl, Stayzilla, Quibi, or a local shop near campus"},
                {"key": "primary_cause", "label": "Primary Root Cause of Failure", "placeholder": "e.g., Premature scaling with negative unit economics / No market need"},
                {"key": "warning_sign", "label": "Early Warning Sign Founders Missed", "placeholder": "e.g., Customers stopped ordering the moment discounts ended"},
                {"key": "prevention_rule", "label": "Your Personal Founder Rule to Prevent This", "placeholder": "e.g., Validate repeat organic usage before spending on ads"}
            ]
        },
        "mcqs": [
            {
                "q": "According to NISP 2019, what should an engineering college's innovation ecosystem prioritize over merely hosting events?",
                "options": [
                    "Maximizing poster counts and seminar photos",
                    "Creating a failure-tolerant experiential pipeline that turns student ideas into validated prototypes and ventures",
                    "Restricting entrepreneurship only to MBA students",
                    "Penalizing students whose prototypes fail during testing"
                ],
                "answer": 1,
                "explanation": "NISP 2019 Sec. 8 & 9 explicitly state that events must not become an end goal and systems must tolerate failure to foster real ventures."
            },
            {
                "q": "Which of the following is statistically the #1 reason early-stage startups fail?",
                "options": [
                    "Not having a fancy office space in Bandra-Kurla Complex",
                    "Building a product with no real market need (weak problem-solution fit)",
                    "Using Python instead of C++",
                    "Not registering a trademark on Day 1"
                ],
                "answer": 1,
                "explanation": "Post-mortem analyses repeatedly show 'No Market Need' is the leading cause of startup failure."
            },
            {
                "q": "What is the primary role of a campus Pre-Incubator like SAKEC TBI for an SY student?",
                "options": [
                    "To guarantee a ₹10 Crore VC cheque immediately",
                    "To help convert an early idea into a validated Proof of Concept (PoC) with mentorship, lab access, and IPR guidance",
                    "To replace all engineering exams",
                    "To sell student projects to third parties"
                ],
                "answer": 1,
                "explanation": "Pre-incubation supports idea validation, PoC/prototype building, mentorship, and readiness before full company incubation."
            },
            {
                "q": "A student startup spends ₹200 in discounts to acquire every ₹120 order and expands to 5 cities in Month 2. Which failure trap is this?",
                "options": [
                    "Premature scaling with negative unit economics",
                    "Over-patenting",
                    "Too much customer discovery",
                    "Bootstrapping discipline"
                ],
                "answer": 0,
                "explanation": "Scaling before proving sustainable unit economics rapidly burns cash—the exact trap that sank several 2015–2016 Indian hyperlocal startups."
            }
        ],
        "reflection_prompt": "Reflect on a startup or local business failure you studied (e.g., TinyOwl, Stayzilla, or a local venture in Mumbai). What went wrong? Why do engineering students often fear failure, and how will you apply 'failure literacy' during this lab?",
        "sjt": {
            "scenario": "Your first hardware prototype for a campus energy monitor short-circuits during a practice review, and classmates laugh. You have 2 weeks until the next checkpoint.",
            "options": [
                "Drop the project and copy a generic software assignment from GitHub instead.",
                "Document the exact circuit failure root cause, ask an EXTC faculty mentor to review the protection diode, and rebuild a safer v2 prototype.",
                "Blame the lab power supply publicly and refuse to test again.",
                "Hide the broken board and submit edited screenshots pretending it worked."
            ],
            "best": 1,
            "worst": 3,
            "explanation": "Treating technical failure as diagnostic data builds real resilience; faking results destroys founder integrity and learning."
        }
    },
    {
        "id": 3,
        "code": "M03",
        "title": "Problem Discovery & Customer Empathy",
        "subtitle": "Master Design Thinking, Jobs-to-be-Done, and non-leading Mom Test interviews",
        "badge": "Empathy Scout",
        "xp_reward": 175,
        "trait": "empathy",
        "policy_anchor": "Design Thinking + IIC Q1 Problem Discovery",
        "theory": [
            {
                "heading": "Fall in Love with the Problem, Not Your Solution",
                "body": "Engineers naturally jump straight to coding or soldering. However, great startups begin with deep Customer Empathy (Stage 1 of Design Thinking). A problem is worth solving only if it is Urgent, Frequent, Expensive (in time or money), and currently solved with painful manual workarounds."
            },
            {
                "heading": "The Mom Test: How to Interview Without Getting Lied To",
                "body": "If you ask someone 'Do you like my app idea?', politeness makes them say 'Yes!'—which is useless data. Rob Fitzpatrick's Mom Test gives 3 golden rules: (1) Talk about their life and past behavior, not your idea; (2) Ask about specifics in the past ('Walk me through the last time this happened'), not hypotheticals ('Would you use this?'); (3) Talk less and listen more."
            },
            {
                "heading": "Jobs-to-be-Done (JTBD) Framework",
                "body": "Customers don't buy a 1/4-inch drill; they hire it to get a 1/4-inch hole. Frame every user need as: 'When I am in [situation], I want to [motivation], so I can [expected outcome].' Understanding the functional, emotional, and social job reveals opportunities competitors miss."
            }
        ],
        "real_world_examples": [
            {
                "title": "Dunzo (Kabeer Biswas) — WhatsApp Concierge Before Coding",
                "story": "Before writing complex logistics software, Dunzo's founder ran a simple WhatsApp group in Bengaluru personally fulfilling errands to discover which tasks users repeatedly paid for."
            },
            {
                "title": "RedBus (Phanindra Sama) — Personal Commute Pain Validated at Scale",
                "story": "After missing a Diwali bus home to Hyderabad due to fragmented offline ticket agents, Phanindra interviewed dozens of bus operators and travelers before building India's first aggregated bus booking platform."
            }
        ],
        "gamified_lab": {
            "type": "empathy_radar",
            "title": "Game: Campus Pain-Point Radar & Interview Log",
            "instructions": "Spot a real friction point around SAKEC or your neighborhood, conduct 2 quick Mom-Test conversations, and record verbatim user quotes.",
            "fields": [
                {"key": "target_user", "label": "Specific User Persona Interviewed", "placeholder": "e.g., First-year commuter taking Harbour Line to Chembur station"},
                {"key": "pain_situation", "label": "Exact Situation & Current Workaround", "placeholder": "e.g., Spends 20 mins daily finding shared auto / checking lab slots"},
                {"key": "verbatim_quote", "label": "One Exact Quote From the User", "placeholder": "e.g., 'I wasted ₹180 last week because...'"},
                {"key": "jtbd_statement", "label": "Jobs-to-be-Done Statement (When..., I want..., so I can...)", "placeholder": "When I..., I want to..., so I can..."}
            ]
        },
        "mcqs": [
            {
                "q": "Which of the following is a GOOD 'Mom Test' customer discovery question?",
                "options": [
                    "Would you pay ₹99/month for our AI study planner app?",
                    "Don't you think college attendance tracking is super annoying?",
                    "Walk me through the last time you struggled to prepare for an exam—what tools did you actually use?",
                    "Do you like the blue theme or gold theme better?"
                ],
                "answer": 2,
                "explanation": "Asking about a specific past event uncovers real behavior and existing workarounds instead of polite hypotheticals."
            },
            {
                "q": "A user says, 'Yes, I'd totally use your app someday!' but currently spends zero minutes and ₹0 trying to fix the problem. What does this signal?",
                "options": [
                    "Guaranteed viral demand",
                    "A 'false positive'—the pain point is likely not urgent enough to drive real adoption",
                    "You should immediately spend ₹50,000 on Instagram ads",
                    "Your pricing is too low"
                ],
                "answer": 1,
                "explanation": "If users aren't already trying clunky workarounds or spending time/money on the problem, it is rarely a 'hair-on-fire' pain point."
            },
            {
                "q": "In the Jobs-to-be-Done framework, a commuter using a Mumbai local train crowd-tracker app is primarily hiring it to:",
                "options": [
                    "Look at React Native UI components",
                    "Reduce commute uncertainty and reach college/work on time with less stress",
                    "Increase their phone's battery consumption",
                    "Support a student's academic mini-project"
                ],
                "answer": 1,
                "explanation": "JTBD focuses on the functional and emotional outcome the user wants to achieve."
            },
            {
                "q": "Why should you interview at least 10–15 users before writing code?",
                "options": [
                    "To collect signatures for attendance",
                    "To spot recurring patterns across real users and avoid building for a single outlier opinion",
                    "Because software cannot be written without 15 signatures",
                    "To pitch your finished app to friends"
                ],
                "answer": 1,
                "explanation": "Patterns across 10–15 structured interviews distinguish genuine market pain from personal bias."
            }
        ],
        "reflection_prompt": "Share one surprising insight from talking to a real person (student, shopkeeper, commuter, or faculty member) about a problem. What assumption did you have BEFORE talking to them, what exact thing did they say, and how did it change your view?",
        "sjt": {
            "scenario": "You believe students need an AI note-summarizer. After 8 interviews, 7 students tell you they already use free PDF tools for notes, but 6 of them independently complain about struggling to find verified internship projects.",
            "options": [
                "Ignore the interview data and build the AI note-summarizer anyway because you already designed the logo.",
                "Dig deeper into the verified-internship pain point with 5 more targeted interviews to validate whether it is a stronger opportunity.",
                "Stop interviewing people because interviews are slowing down coding.",
                "Tell the students they are wrong and explain why they really need a note-summarizer."
            ],
            "best": 1,
            "worst": 3,
            "explanation": "Following real user-pulled pain points is the heart of Customer Empathy; arguing with customers guarantees building an unwanted product."
        }
    },
    {
        "id": 4,
        "code": "M04",
        "title": "Ideation, Value Proposition & Multidisciplinary Teams",
        "subtitle": "Design sharp Value Propositions and form complementary cross-department teams",
        "badge": "Value Architect",
        "xp_reward": 175,
        "trait": "networking",
        "policy_anchor": "NISP Sec. 5(b) Crazy Quilt + Value Proposition Canvas",
        "theory": [
            {
                "heading": "Structured Ideation Beyond Random Brainstorming",
                "body": "Strong engineering ideas emerge from structured tools like SCAMPER (Substitute, Combine, Adapt, Modify, Put to another use, Eliminate, Reverse) and How-Might-We (HMW) framing. Always generate 10+ divergent ideas before converging on one."
            },
            {
                "heading": "The Value Proposition Canvas (Osterwalder)",
                "body": "A Value Proposition achieves 'Fit' when your Product/Service explicitly maps to three customer realities: Customer Jobs (what they are trying to do), Pain Relievers (how you kill specific frustrations), and Gain Creators (measurable benefits like 5x speed or 60% lower cost). Vague claims like 'AI-powered and user-friendly' are NOT value propositions."
            },
            {
                "heading": "Crazy Quilt: Why Multidisciplinary Teams Win",
                "body": "NISP 2019 actively encourages breaking departmental silos. A team mixing SAKEC EXTC/VLSI/ECS (hardware/sensors) with COMPS/IT/AI&DS/Cyber Security (cloud, AI, security) plus strong communication skills builds vastly stronger products than four identical coders."
            }
        ],
        "real_world_examples": [
            {
                "title": "BoAt (Aman Gupta & Sameer Mehta) — Sharp Value Proposition for Indian Youth",
                "story": "Instead of competing with Bose on audiophile acoustics, BoAt targeted Indian youth's exact pain: fragile cables and overpriced imported earphones—delivering durable, bass-heavy lifestyle audio at ₹999–₹1,999."
            },
            {
                "title": "Pixxel (Awais Ahmed & Kshitij Khandelwal) — Student Cross-Disciplinary Collaboration",
                "story": "Started by BITS Pilani undergraduates combining mechanical, aerospace, and software skills to build hyperspectral earth-imaging microsatellites."
            }
        ],
        "gamified_lab": {
            "type": "vpc_matchmaker",
            "title": "Game: Value Proposition & Dream Team Builder",
            "instructions": "Craft a razor-sharp Value Proposition (no buzzwords!) and map your ideal 3-role cross-department SAKEC squad.",
            "fields": [
                {"key": "hmw_question", "label": "How-Might-We (HMW) Framing", "placeholder": "How might we help [user] achieve [outcome] without [pain]?"},
                {"key": "pain_reliever", "label": "Top Pain Reliever (Specific & Measurable)", "placeholder": "e.g., Cuts clinic OPD wait uncertainty from 60 mins to <5 mins via WhatsApp"},
                {"key": "gain_creator", "label": "Top Gain Creator", "placeholder": "e.g., Works in Marathi/Hindi with zero app install"},
                {"key": "squad_roles", "label": "Cross-Department Squad Needed (e.g., EXTC + AI&DS + COMPS)", "placeholder": "Hardware/IoT (EXTC) + ML Backend (AI&DS) + UX & Outreach (IT)"}
            ]
        },
        "mcqs": [
            {
                "q": "Which of the following is the STRONGEST Value Proposition statement?",
                "options": [
                    "An innovative, next-generation, AI-powered platform for everyone.",
                    "Solar-powered ₹3,500 soil sensor + Marathi WhatsApp alerts that cut farm water waste by 30% for Nashik grape growers.",
                    "A smart app with modern UI and cloud database.",
                    "The Uber of agriculture."
                ],
                "answer": 1,
                "explanation": "Great value propositions specify the exact customer, concrete mechanism, and measurable outcome."
            },
            {
                "q": "In Sarasvathy's 'Crazy Quilt' principle applied at SAKEC, what is the best way to form an SY lab venture team?",
                "options": [
                    "Pick only your 3 closest bench-mates who all have the exact same skillset",
                    "Partner with committed peers from complementary departments (e.g., EXTC hardware + COMPS/AI&DS software + customer outreach)",
                    "Work completely alone so you never have to negotiate",
                    "Add 10 names to the team list even if 7 don't contribute"
                ],
                "answer": 1,
                "explanation": "Complementary cross-disciplinary co-founders bring new means, technical breadth, and stronger execution."
            },
            {
                "q": "In the SCAMPER ideation method, what does 'E' (Eliminate) help founders discover?",
                "options": [
                    "How to eliminate customer interviews",
                    "Which unnecessary, costly features can be removed to make a simpler, cheaper breakthrough product",
                    "How to eliminate your co-founders",
                    "How to remove safety testing"
                ],
                "answer": 1,
                "explanation": "Eliminating bloat (like Southwest Airlines eliminating assigned seats/meals, or WhatsApp eliminating ads) often creates huge value."
            },
            {
                "q": "When does 'Problem-Solution Fit' occur on the Value Proposition Canvas?",
                "options": [
                    "When your logo looks professional",
                    "When your Pain Relievers and Gain Creators demonstrably solve the customer's highest-priority Jobs and Pains",
                    "When you add 25 extra features nobody requested",
                    "When your friends upvote your presentation"
                ],
                "answer": 1,
                "explanation": "Fit happens when product features directly address verified top-priority customer pains."
            }
        ],
        "reflection_prompt": "Look at your chosen idea's Value Proposition. What is one vague buzzword you removed to make it sharper, and which other SAKEC engineering department's skill would make your solution 2x stronger? How will you reach out to someone from that department?",
        "sjt": {
            "scenario": "Your team has 3 Computer Engineering students building an IoT air-quality monitor, and you are struggling with sensor calibration and PCB power regulation.",
            "options": [
                "Fake the sensor readings with random numbers in Python so nobody notices.",
                "Walk over to the EXTC / ECS / VLSI department, explain your project, and invite a committed hardware student to join as co-builder.",
                "Spend 6 weeks guessing electronics from random videos without asking anyone.",
                "Remove the hardware completely and just submit a PowerPoint slide."
            ],
            "best": 1,
            "worst": 0,
            "explanation": "Proactive cross-branch networking (Crazy Quilt) solves real capability gaps; faking data is an integrity failure."
        }
    },
    {
        "id": 5,
        "code": "M05",
        "title": "Market Research & Bottom-Up Sizing (TAM / SAM / SOM)",
        "subtitle": "Replace '1% of India' guesswork with credible bottom-up market sizing and competitor mapping",
        "badge": "Market Strategist",
        "xp_reward": 175,
        "trait": "opportunity",
        "policy_anchor": "Opportunity Recognition + Market Viability",
        "theory": [
            {
                "heading": "Why '1% of a Billion-Dollar Market' Fails Investor & Mentor Scrutiny",
                "body": "Top-down sizing ('India's EdTech market is $10B, if we get just 1% we make $100M!') is a classic rookie mistake. Experienced mentors expect Bottom-Up Sizing: (Exact number of reachable customers in your beachhead segment) × (Realistic Annual Revenue per customer in INR)."
            },
            {
                "heading": "TAM, SAM, and SOM Clearly Defined",
                "body": "TAM (Total Addressable Market): Total revenue if 100% of India/global target users bought your product. SAM (Serviceable Available Market): The slice you can realistically serve with your current language, geography, and channel (e.g., engineering colleges & SMEs in Maharashtra). SOM (Serviceable Obtainable Market): Your concrete 2–3 year capture target (e.g., 250 paying Mumbai clinics × ₹12,000/yr = ₹30 Lakh/yr)."
            },
            {
                "heading": "Direct vs. Indirect Competitors",
                "body": "Never say 'We have no competitors!' Even if no exact app exists, your indirect competitor is the status quo—Excel sheets, WhatsApp groups, pen-and-paper registers, or doing nothing. Map competitors across Price, Convenience, Accuracy, and India-local fit to find your uncontested wedge."
            }
        ],
        "real_world_examples": [
            {
                "title": "Khatabook — Competing Against Pen-and-Paper Ledgers",
                "story": "Khatabook's real competitor wasn't Tally; it was the red cloth-bound bahi-khata ledger used by 6 Crore Indian kirana shops. By making WhatsApp payment reminders effortless in regional languages, it captured millions of SMEs."
            },
            {
                "title": "PhysicsWallah (Alakh Pandey) — Underserved Tier-2/3 Beachhead",
                "story": "While rivals priced JEE/NEET coaching at ₹60,000+, PhysicsWallah sized the massive underserved Tier-2/3 student segment willing to pay ₹3,000–₹4,500 and scaled profitably."
            }
        ],
        "gamified_lab": {
            "type": "tam_calculator",
            "title": "Game: Interactive India TAM / SAM / SOM Calculator",
            "instructions": "Plug realistic bottom-up numbers for your venture's Mumbai/Maharashtra beachhead to compute your 3-year SOM in INR and identify your #1 indirect competitor.",
            "fields": [
                {"key": "beachhead_count", "label": "Reachable Beachhead Customers in Mumbai/MMR (Number)", "placeholder": "e.g., 500 clinics or 15000 college students"},
                {"key": "annual_price_inr", "label": "Expected Annual Price per Customer (INR)", "placeholder": "e.g., 6000"},
                {"key": "capture_pct", "label": "Realistic 3-Year Capture % (e.g., 5 to 15)", "placeholder": "e.g., 10"},
                {"key": "indirect_comp", "label": "Biggest Indirect Competitor (Current Workaround)", "placeholder": "e.g., Manual paper registers & WhatsApp groups"}
            ]
        },
        "mcqs": [
            {
                "q": "Which market sizing calculation is Bottom-Up and credible for a Mumbai clinic SaaS startup?",
                "options": [
                    "Global healthcare is $8 Trillion; capturing 0.001% gives $80 Million.",
                    "There are ~4,000 polyclinics in Mumbai MMR; targeting 5% (200 clinics) at ₹12,000/year gives a ₹24 Lakh SOM.",
                    "Everyone in India visits a doctor, so our market is 140 Crore people.",
                    "Healthcare grows at 20% CAGR so we will become a unicorn in 2 years."
                ],
                "answer": 1,
                "explanation": "Bottom-up sizing multiplies verifiable customer counts by realistic INR annual pricing."
            },
            {
                "q": "A student team claims 'We have zero competitors!' What is the most accurate critique?",
                "options": [
                    "That proves the idea is a guaranteed monopoly.",
                    "Every real problem already has an indirect competitor or manual workaround (Excel, paper, WhatsApp, or inaction).",
                    "Investors love hearing 'no competitors' because it means zero marketing needed.",
                    "It means the team shouldn't do market research."
                ],
                "answer": 1,
                "explanation": "Claiming zero competitors signals either poor research or a problem nobody cares enough to solve."
            },
            {
                "q": "What is a 'Beachhead Market'?",
                "options": [
                    "Selling only to coastal cities",
                    "A small, tightly defined initial customer segment you can dominate fast before expanding",
                    "Launching in 20 countries on Day 1",
                    "Only targeting Fortune 500 corporations"
                ],
                "answer": 1,
                "explanation": "A narrow beachhead (like Chembur clinics or Mumbai engineering colleges) concentrates limited student resources for fast early wins."
            },
            {
                "q": "Between TAM, SAM, and SOM, which number directly guides your Year 1–3 sales execution plan?",
                "options": [
                    "Global TAM",
                    "SOM (Serviceable Obtainable Market)",
                    "India's total GDP",
                    "Competitor valuation"
                ],
                "answer": 1,
                "explanation": "SOM represents the concrete, reachable customers and revenue you can actually win in 2–3 years."
            }
        ],
        "reflection_prompt": "Show your exact bottom-up SOM math for your idea (Customers × INR Price × Realistic % Capture). Which indirect competitor (manual habit or free tool) will be hardest to beat, and why would a customer switch to you?",
        "sjt": {
            "scenario": "While researching competitors for your student budget-tracking app, you discover 4 well-funded Indian apps already offer automated SMS expense tracking for free.",
            "options": [
                "Hide those 4 competitors from your presentation so mentors don't know.",
                "Analyze 50 one-star Play Store reviews of those 4 apps to find an unserved niche pain (e.g., shared PG/hostel bill splitting or privacy-first offline tracking) and differentiate there.",
                "Copy their exact feature list and hope students download yours.",
                "Claim your app is better simply because you are students."
            ],
            "best": 1,
            "worst": 0,
            "explanation": "Mining competitor negative reviews is one of the fastest ways to spot real opportunity gaps; hiding competitors destroys credibility."
        }
    },
    {
        "id": 6,
        "code": "M06",
        "title": "Business Models & Interactive Lean Canvas",
        "subtitle": "Map your entire venture onto a 1-page living Lean Canvas instead of a static 40-page plan",
        "badge": "Canvas Master",
        "xp_reward": 200,
        "trait": "risk",
        "policy_anchor": "Ash Maurya Lean Canvas + IIC Q2 Validation",
        "theory": [
            {
                "heading": "Why Lean Canvas Beats a Traditional Business Plan for Student Startups",
                "body": "Ash Maurya adapted Osterwalder's Business Model Canvas into the 9-block Lean Canvas specifically for early-stage startups: Problem, Customer Segments, Unique Value Proposition, Solution, Channels, Revenue Streams, Cost Structure, Key Metrics, and Unfair Advantage. It fits on 1 page and updates weekly as you learn."
            },
            {
                "heading": "Choosing the Right Revenue Model in India",
                "body": "Common models for engineering ventures: (1) B2B SaaS Subscription (monthly/annual INR fee—predictable cash flow), (2) Hardware + AMC/SaaS (one-time device sale + recurring telemetry fee), (3) Transaction Commission / Marketplace (5–15% take rate), (4) Freemium (free student tier, paid pro/institutional tier). Match pricing to who actually holds the budget!"
            },
            {
                "heading": "Spotting Your 'Riskiest Assumption'",
                "body": "Every Lean Canvas is a collection of untested guesses. Instead of testing easy assumptions first, identify the single 'leap-of-faith' assumption that—if false—kills the whole model (e.g., 'Will college principals pay ₹25,000/yr?' or 'Can our sensor survive monsoon humidity?') and test THAT first."
            }
        ],
        "real_world_examples": [
            {
                "title": "Razorpay — Developer-First Channel & Usage Revenue",
                "story": "Instead of charging heavy setup fees like legacy bank gateways, Razorpay gave Indian startups clean APIs with 0 setup fee and earned a small ~2% transaction fee only when merchants got paid."
            },
            {
                "title": "Fasal (AgriTech Hardware + SaaS) — Solving Hardware Margin Limits",
                "story": "Combined farm-level IoT microclimate hardware with recurring crop advisory subscriptions so revenue scaled continuously after initial sensor deployment."
            }
        ],
        "gamified_lab": {
            "type": "lean_canvas",
            "title": "Game: 1-Page Interactive Lean Canvas Builder",
            "instructions": "Fill the core blocks of your venture's Lean Canvas below and highlight your single riskiest assumption to test.",
            "fields": [
                {"key": "top_problem", "label": "1. Top Problem & Customer Segment", "placeholder": "Who has the pain and what are the top 2 frustrations?"},
                {"key": "uvp_channels", "label": "2. Unique Value Prop & Channels (How you reach them)", "placeholder": "e.g., College WhatsApp communities, FPO demo days, LinkedIn B2B outreach"},
                {"key": "revenue_costs", "label": "3. Revenue Streams (INR) & Key Cost Drivers", "placeholder": "e.g., ₹499/mo SaaS vs. cloud hosting + sensor BOM"},
                {"key": "riskiest_assumption", "label": "4. Your #1 Riskiest Assumption to Validate Next", "placeholder": "e.g., Clinics will pay ₹999/mo after a 14-day free trial"}
            ]
        },
        "mcqs": [
            {
                "q": "In a Lean Canvas, what qualifies as a genuine 'Unfair Advantage'?",
                "options": [
                    "Working hard and being passionate",
                    "Something that cannot be easily copied or bought overnight—such as a patent, exclusive dataset, or deep domain partnership",
                    "Having a lower price than competitors",
                    "Using a popular free UI template"
                ],
                "answer": 1,
                "explanation": "Passion and lower pricing are easily copied; true unfair advantages include IP, proprietary data, network effects, or exclusive partnerships."
            },
            {
                "q": "Your startup builds a free app for students, expecting colleges to pay for an analytics dashboard. Who is the USER and who is the PAYING CUSTOMER?",
                "options": [
                    "Both are students",
                    "Students are the Users; College Management/Institutes are the Paying Customers",
                    "Both are advertisers",
                    "There is no difference"
                ],
                "answer": 1,
                "explanation": "In B2B2C / EdTech models, you must deliver value to Users (adoption) AND clear ROI to Paying Customers (revenue)."
            },
            {
                "q": "Which block of the Lean Canvas tracks whether your business is actually healthy (e.g., Repeat Usage, Pilot-to-Paid Conversion)?",
                "options": [
                    "Key Metrics",
                    "Unfair Advantage",
                    "Problem",
                    "Logo & Branding"
                ],
                "answer": 0,
                "explanation": "Key Metrics measure actionable traction rather than vanity metrics like page views."
            },
            {
                "q": "Why should a hardware student startup consider pairing a device sale with a recurring SaaS/AMC subscription?",
                "options": [
                    "To make the product harder to buy",
                    "To build predictable recurring revenue and higher Customer Lifetime Value (LTV) beyond a one-time margin",
                    "Because hardware cannot be sold in India",
                    "To avoid talking to customers after delivery"
                ],
                "answer": 1,
                "explanation": "Hardware-as-a-Service (HaaS) or Hardware+SaaS improves long-term sustainability and customer retention."
            }
        ],
        "reflection_prompt": "Examine the Lean Canvas you drafted. Identify your single riskiest assumption (the one that could break your business model) and design a concrete 7-day experiment under ₹1,000 to prove or disprove it.",
        "sjt": {
            "scenario": "Your team's Lean Canvas assumes B2B SMEs will pay ₹2,500/month, but 4 out of 5 shop owners you spoke to said they only want to pay ₹300/month.",
            "options": [
                "Keep ₹2,500/month in your slides anyway so your revenue projections look impressive.",
                "Re-evaluate your target segment or cost structure—either target larger SMEs with higher pain or redesign a self-serve ₹299/month model with near-zero support cost.",
                "Give it away 100% free forever with no revenue plan.",
                "Stop talking to shop owners because they don't understand technology."
            ],
            "best": 1,
            "worst": 0,
            "explanation": "Calibrating your business model to real willingness-to-pay is essential risk calibration; faking spreadsheet pricing guarantees failure."
        }
    },
    {
        "id": 7,
        "code": "M07",
        "title": "Low-Fidelity Prototyping, MVP & TRL 1–4",
        "subtitle": "Build fast, ugly prototypes to maximize learning per rupee and climb the TRL ladder",
        "badge": "Prototype Builder",
        "xp_reward": 200,
        "trait": "effectuation",
        "policy_anchor": "AICTE IDEA Lab + YUKTI-NIR TRL 1–4",
        "theory": [
            {
                "heading": "What an MVP Really Is (and Isn't)",
                "body": "A Minimum Viable Product (MVP) is NOT a buggy, half-finished final product—it is the smallest experiment that delivers core value and tests your riskiest assumption. Types of MVPs: (1) Concierge/Manual MVP (do it manually via WhatsApp/Sheets first), (2) Clickable Prototype (Figma), (3) Wizard-of-Oz MVP (looks automated to user, human runs backend), (4) Breadboard/3D-Printed 'Ugly' Hardware PoC."
            },
            {
                "heading": "The Build–Measure–Learn Loop (Eric Ries)",
                "body": "Minimize total time through the loop: Build a minimal test artifact → Measure real user behavior (completion rate, repeat use, pre-orders) → Learn whether to Persevere (double down) or Pivot (change segment, feature, or channel)."
            },
            {
                "heading": "Technology Readiness Levels (TRL 1 to TRL 4 for SY Engineers)",
                "body": "Aligned with MoE's YUKTI-NIR: TRL 1 = Basic principles observed; TRL 2 = Technology concept formulated; TRL 3 = Experimental Proof of Concept (PoC); TRL 4 = Small-scale 'ugly' prototype validated in a lab environment. Reaching TRL 3–4 during your SY lab makes your team immediately eligible for SAKEC TBI Pre-Incubation and national hackathons."
            }
        ],
        "real_world_examples": [
            {
                "title": "Dropbox — The 3-Minute Explainer Video MVP",
                "story": "Before spending years building cross-OS file syncing, Drew Houston recorded a 3-minute demo video showing how Dropbox would work; overnight beta signups jumped from 5,000 to 75,000—proving demand before heavy engineering."
            },
            {
                "title": "Zappos — Wizard-of-Oz Retail MVP",
                "story": "Nick Swinmurn didn't buy a shoe warehouse; he photographed shoes at local stores, posted them online, and when someone ordered, he walked into the store, bought the pair at retail, and shipped it—proving people would buy shoes online."
            }
        ],
        "gamified_lab": {
            "type": "mvp_slicer",
            "title": "Game: 7-Day MVP Scope Slicer & TRL Climber",
            "instructions": "Slice away 80% of non-essential features and define your leanest 7-day MVP + current TRL target.",
            "fields": [
                {"key": "mvp_type", "label": "Chosen MVP Type (Concierge / Figma / Wizard-of-Oz / Breadboard PoC)", "placeholder": "e.g., Clickable Figma mockup + WhatsApp bot test"},
                {"key": "must_have_feature", "label": "Single Must-Have Feature for Week 1", "placeholder": "e.g., Instant QR queue token with live wait-time SMS"},
                {"key": "cut_features", "label": "3 Features You Are Deliberately CUTTING for Now", "placeholder": "e.g., Dark mode, payment gateway, AI chatbot dashboard"},
                {"key": "trl_target", "label": "Target TRL by End of Semester (TRL 1–4) & Proof Metric", "placeholder": "e.g., TRL 4 lab prototype tested by 15 SAKEC students"}
            ]
        },
        "mcqs": [
            {
                "q": "In MoE's YUKTI-NIR framework, what does TRL 4 represent?",
                "options": [
                    "A vague idea written on a napkin",
                    "A small-scale working ('ugly') prototype validated in a laboratory environment",
                    "A publicly listed stock-market company",
                    "A finished mass-manufactured consumer product sold in 10 countries"
                ],
                "answer": 1,
                "explanation": "TRL 4 is a functional laboratory-validated prototype—the ideal milestone for an engineering lab venture."
            },
            {
                "q": "Your team wants to test if students will rent lab components peer-to-peer. What is the fastest MVP?",
                "options": [
                    "Build a custom blockchain smart-contract platform over 5 months",
                    "Create a Google Form + campus WhatsApp group for 10 days and manually match lenders and borrowers",
                    "Rent a commercial warehouse in Chembur",
                    "Wait until you learn Kubernetes"
                ],
                "answer": 1,
                "explanation": "A Concierge MVP using Google Forms + WhatsApp validates real demand in days at zero cost."
            },
            {
                "q": "Which metric is an ACTIONABLE validation metric (not a vanity metric) for an MVP test?",
                "options": [
                    "Total Instagram likes on your poster",
                    "Percentage of pilot users who return and use the prototype a second time in Week 2",
                    "Number of lines of code in your repository",
                    "Number of slides in your deck"
                ],
                "answer": 1,
                "explanation": "Repeat usage and willingness to pay/commit measure real value; likes and lines of code are vanity metrics."
            },
            {
                "q": "After testing your prototype with 10 users, 8 get confused at Step 2 and drop off. What should you do in the Build–Measure–Learn loop?",
                "options": [
                    "Blame users for not reading the manual",
                    "Simplify Step 2 immediately and re-test with 5 fresh users within 48 hours",
                    "Add 6 more features to distract them",
                    "Stop user testing permanently"
                ],
                "answer": 1,
                "explanation": "Rapid iteration on observed usability friction is the core of Build–Measure–Learn."
            }
        ],
        "reflection_prompt": "Describe the leanest prototype/MVP you built or sketched for this module. What 3 tempting features did you cut to ship faster, and what happened when a real person tried it?",
        "sjt": {
            "scenario": "Demo Day is in 10 days. One teammate wants to spend 8 days building custom login animations and a dark-mode settings page; meanwhile, the core sensor/algorithm hasn't been tested on real data yet.",
            "options": [
                "Let them polish animations for 8 days because looks matter most.",
                "Freeze UI polish immediately, prioritize getting the core problem-solving engine working on real test data by Day 4, and test with 5 users before Demo Day.",
                "Cancel Demo Day participation.",
                "Hardcode fake outputs for the core algorithm so the animations look smooth."
            ],
            "best": 1,
            "worst": 3,
            "explanation": "Core value validation always precedes cosmetic polish; faking core functionality violates engineering ethics and wastes learning."
        }
    },
    {
        "id": 8,
        "code": "M08",
        "title": "Unit Economics, Bootstrapping & Indian Startup Grants",
        "subtitle": "Master CAC, LTV, Gross Margin, Runway, and non-dilutive student grants in India",
        "badge": "Finance Strategist",
        "xp_reward": 200,
        "trait": "risk",
        "policy_anchor": "NIDHI-PRAYAS / MSME / MSInS Policy 2025",
        "theory": [
            {
                "heading": "Unit Economics Every Engineer Must Know",
                "body": "Even brilliant tech dies if unit economics are broken. Four essential numbers: (1) Gross Margin = (Price − Variable Cost) ÷ Price; (2) CAC (Customer Acquisition Cost) = Marketing & Sales Spend ÷ New Paying Customers; (3) LTV (Lifetime Value) = Monthly Gross Profit per Customer × Average Months Retained; (4) Runway = Cash in Bank ÷ Monthly Net Burn. Healthy rule of thumb: LTV should be at least 3× CAC."
            },
            {
                "heading": "Non-Dilutive Student & Early-Stage Grants in India",
                "body": "You do NOT need to give away equity on Day 1. Indian student innovators can access non-dilutive grants via campus incubators: DST NIDHI-PRAYAS (up to ₹10 Lakh for physical prototyping), MSME Idea Hackathon (up to ₹15 Lakh), BIRAC BIG (up to ₹50 Lakh for MedTech/Bio), RKVY-RAFTAAR (up to ₹25 Lakh for AgriTech), Startup India Seed Fund Scheme (SISFS), and Maharashtra State Innovation Society (MSInS) Policy 2025 schemes."
            },
            {
                "heading": "Bootstrapping & Capital Efficiency",
                "body": "Using cloud startup credits (AWS/Google/Azure), college lab equipment, and early paid pilots stretches your runway without diluting ownership. Raise external equity only after proving repeatable unit economics."
            }
        ],
        "real_world_examples": [
            {
                "title": "DST NIDHI-PRAYAS Grantees — Hardware From Lab to Pilot",
                "story": "Hundreds of Indian student hardware startups (assistive devices, agri-sensors, drones) built their first functional molds and PCBs using ₹5–10 Lakh non-dilutive NIDHI-PRAYAS grants without giving up founder equity."
            },
            {
                "title": "BYJU'S vs. Bootstrapped EdTech — The CAC/LTV Warning",
                "story": "When sales-force CAC exceeds customer LTV and refunds spike, even billion-dollar valuations collapse. Disciplined unit economics protect founders regardless of funding cycles."
            }
        ],
        "gamified_lab": {
            "type": "unit_econ_sim",
            "title": "Game: Unit Economics & Runway Simulator",
            "instructions": "Test your startup's pricing, variable cost, and CAC below to check whether you achieve a healthy LTV:CAC ≥ 3x ratio, and pick your #1 matching Indian grant.",
            "fields": [
                {"key": "price_inr", "label": "Monthly or Unit Selling Price (INR)", "placeholder": "e.g., 500"},
                {"key": "var_cost_inr", "label": "Variable Cost per Unit/User (INR — BOM/API/Delivery)", "placeholder": "e.g., 120"},
                {"key": "cac_inr", "label": "Estimated CAC (INR to acquire 1 paying customer)", "placeholder": "e.g., 400"},
                {"key": "target_grant", "label": "Best-Fit Indian Non-Dilutive Grant & Why", "placeholder": "e.g., DST NIDHI-PRAYAS (up to ₹10L) for our IoT prototype"}
            ]
        },
        "mcqs": [
            {
                "q": "A SaaS startup charges ₹500/month, has ₹100/month variable server cost, retains customers for 10 months, and spends ₹1,000 CAC. What is its LTV and LTV:CAC ratio?",
                "options": [
                    "LTV = ₹4,000; LTV:CAC = 4:1 (Healthy)",
                    "LTV = ₹500; LTV:CAC = 0.5:1 (Unhealthy)",
                    "LTV = ₹1,000; LTV:CAC = 1:1",
                    "LTV = ₹5,000; LTV:CAC = 10:1"
                ],
                "answer": 0,
                "explanation": "Monthly gross profit = ₹500 − ₹100 = ₹400. Over 10 months, LTV = ₹4,000. ₹4,000 / ₹1,000 = 4:1 (exceeds the 3:1 benchmark)."
            },
            {
                "q": "Why are grants like DST NIDHI-PRAYAS or MSME Idea Hackathon called 'non-dilutive'?",
                "options": [
                    "Because you must repay them at 24% interest",
                    "Because founders receive prototype funding without giving up equity ownership in their startup",
                    "Because they are only for software companies",
                    "Because you don't need a prototype"
                ],
                "answer": 1,
                "explanation": "Non-dilutive grants fund PoC/prototyping without diluting founder equity."
            },
            {
                "q": "Your startup has ₹3,00,000 in the bank, earns ₹40,000/month revenue, and spends ₹1,00,000/month total. What is your monthly Net Burn and Runway?",
                "options": [
                    "Net Burn = ₹60,000/mo; Runway = 5 months",
                    "Net Burn = ₹1,00,000/mo; Runway = 3 months",
                    "Net Burn = ₹40,000/mo; Runway = 7.5 months",
                    "Net Burn = ₹1,40,000/mo; Runway = 2 months"
                ],
                "answer": 0,
                "explanation": "Net Burn = ₹1,00,000 − ₹40,000 = ₹60,000/month. Runway = ₹3,00,000 ÷ ₹60,000 = 5 months."
            },
            {
                "q": "If your Gross Margin is negative (variable cost exceeds selling price), what happens when you double sales volume?",
                "options": [
                    "You become profitable twice as fast",
                    "You lose money twice as fast",
                    "Your LTV automatically triples",
                    "Your CAC drops to zero"
                ],
                "answer": 1,
                "explanation": "Negative unit margin means every additional sale accelerates cash burn."
            }
        ],
        "reflection_prompt": "Walk through your venture's basic unit economics (Price, Variable Cost, CAC, and Gross Margin in INR). Which single cost lever could you reduce using student/campus resources, and which Indian grant scheme fits your domain best?",
        "sjt": {
            "scenario": "You need ₹2 Lakh to build 10 field-test hardware units. An informal acquaintance offers ₹2 Lakh cash immediately in exchange for 45% equity in your startup before you even incorporate.",
            "options": [
                "Sign away 45% equity immediately because ₹2 Lakh sounds huge right now.",
                "Politely decline the 45% dilution, apply for non-dilutive NIDHI-PRAYAS / MSME / SAKEC TBI prototype support, or raise ₹2 Lakh via paid pilot pre-orders.",
                "Take the money with no written agreement.",
                "Abandon the hardware prototype."
            ],
            "best": 1,
            "worst": 0,
            "explanation": "Giving away 45% equity for ₹2 Lakh destroys your cap table before launch; non-dilutive grants and customer pre-orders protect founder equity."
        }
    },
    {
        "id": 9,
        "code": "M09",
        "title": "IPR, Patents & Startup Legal Foundations",
        "subtitle": "Protect your engineering inventions under Indian IP law and understand NISP 2019 ownership",
        "badge": "IP Guardian",
        "xp_reward": 200,
        "trait": "opportunity",
        "policy_anchor": "NISP 2019 Sec. 4 + Indian Patents Act & DPIIT",
        "theory": [
            {
                "heading": "The 5 Types of Intellectual Property Every Engineer Should Know",
                "body": "1) Patent: Protects a novel, non-obvious, industrially applicable invention (20 years; note under Indian Patents Act Section 3(k), pure algorithms/computer programs per se aren't patentable unless tied to a technical effect/hardware). 2) Industrial Design: Protects unique physical shape/aesthetics of a device. 3) Copyright: Automatically protects source code, UI text, videos, and documentation. 4) Trademark: Protects your brand name and logo. 5) Trade Secret: Confidential know-how (e.g., proprietary training datasets)."
            },
            {
                "heading": "Golden Rule: File BEFORE Publishing!",
                "body": "Publicly publishing a research paper, uploading full invention details to GitHub, or presenting novel technical details publicly BEFORE filing a Provisional Patent Application can destroy 'novelty' under Indian Patent Law. Always run a free prior-art search on InPASS (Indian Patent Advanced Search System) and Google Patents first!"
            },
            {
                "heading": "NISP 2019 IP Ownership & Company Entities in India",
                "body": "Under NISP 2019 Sec. 4, if you invent outside curriculum without substantial institute funds/facilities, you retain 100% IP ownership. If developed using substantial institute labs/funds, IP is jointly owned with fair startup licensing (capped at ≤4% royalty or 1–4% equity). When ready to commercialize, common Indian entities are Private Limited (best for VC/ESOPs & DPIIT Startup India recognition), LLP, or OPC."
            }
        ],
        "real_world_examples": [
            {
                "title": "Startup India Patent Rebate — 80% Fee Reduction",
                "story": "DPIIT-recognized Indian startups receive an 80% rebate on patent filing fees and expedited examination, cutting official filing costs dramatically for student founders."
            },
            {
                "title": "SAKEC TBI Incubated Ventures (Pvt. Ltd. & Pre-Incubation)",
                "story": "Student teams at SAKEC progress from Pre-Incubation PoC and IPR disclosure to Private Limited incorporation with CIN/PAN/DPIIT registration through guided TBI mentorship."
            }
        ],
        "gamified_lab": {
            "type": "ip_classifier",
            "title": "Game: IP Shield Classifier & Prior-Art Search Log",
            "instructions": "Classify the protectable IP assets of your venture and record 3 prior-art search keywords you checked on Google Patents / InPASS.",
            "fields": [
                {"key": "primary_ip_type", "label": "Primary IP Asset Type (Patent / Design / Copyright / Trademark / Trade Secret)", "placeholder": "e.g., Utility Patent for sensor circuit + Copyright for app code + Trademark for brand"},
                {"key": "prior_art_keywords", "label": "3 Prior-Art Search Keywords You Tested", "placeholder": "e.g., 'LoRaWAN soil moisture solar node', 'vernacular irrigation alert'"},
                {"key": "novelty_gap", "label": "How Your Invention Differs From Existing Prior Art", "placeholder": "e.g., Eliminates cellular SIM cost via low-power mesh relay"},
                {"key": "entity_plan", "label": "Future Legal Entity Choice When Ready (Pvt. Ltd. / LLP / Sole Prop)", "placeholder": "e.g., Private Limited for DPIIT recognition and investor readiness"}
            ]
        },
        "mcqs": [
            {
                "q": "Your team invents a novel low-cost prosthetic sensor circuit. You are invited to publish full schematics in a conference paper next week. What should you do FIRST?",
                "options": [
                    "Publish the full schematics immediately and file a patent 2 years later",
                    "Run a prior-art check and file a Provisional Patent Application via the IPR Cell BEFORE public disclosure",
                    "Post the circuit on Instagram first to establish patent rights",
                    "File a Trademark instead of a Patent"
                ],
                "answer": 1,
                "explanation": "Public disclosure before filing can destroy patent novelty. A Provisional Patent secures your priority date quickly."
            },
            {
                "q": "Under Indian IP law, which protection best covers your startup's brand name and logo?",
                "options": [
                    "Patent",
                    "Trademark",
                    "Industrial Design",
                    "Geographical Indication"
                ],
                "answer": 1,
                "explanation": "Trademarks protect brand names, logos, and taglines in commerce."
            },
            {
                "q": "Under Indian Patents Act Section 3(k), when can a software-related engineering innovation qualify for patent protection?",
                "options": [
                    "Any simple Python script is automatically patented",
                    "When it demonstrates a concrete technical effect, hardware integration, or technical solution to a technical problem—not an abstract business rule or code per se",
                    "Software can never be protected by any IP right at all",
                    "Only if it is written in Assembly language"
                ],
                "answer": 1,
                "explanation": "Pure source code is protected by Copyright; software inventions require demonstrable technical effect/hardware synergy for patents under Sec. 3(k)."
            },
            {
                "q": "Why do venture-backed Indian startups prefer a Private Limited (Pvt. Ltd.) structure over Sole Proprietorship?",
                "options": [
                    "Limited liability, easy equity/ESOP issuance to co-founders and investors, and DPIIT Startup India eligibility",
                    "Zero compliance requirements ever",
                    "It is free of all taxes forever",
                    "Only Pvt. Ltd. companies can open a bank account"
                ],
                "answer": 0,
                "explanation": "Pvt. Ltd. protects personal assets (limited liability) and supports equity investment and ESOPs."
            }
        ],
        "reflection_prompt": "What is the most valuable intellectual property in your current lab idea (code, hardware design, dataset, or brand)? What mistake could accidentally expose or lose it, and what exact step will you take via SAKEC IPR Cell before publishing?",
        "sjt": {
            "scenario": "Your co-founder wants to push your team's entire novel hardware firmware and algorithm to a public GitHub repository before your IPR Cell review next month so it looks good on their resume.",
            "options": [
                "Approve making it public immediately without checking patentability.",
                "Keep the repository private until the IPR Cell evaluates patentability and files a provisional application if warranted, while letting your co-founder showcase a high-level demo video on their resume.",
                "Delete all the code so nobody can steal it.",
                "Remove your co-founder from the team without talking to them."
            ],
            "best": 1,
            "worst": 0,
            "explanation": "Keeping the repo private protects patent novelty while a high-level demo still showcases engineering skill."
        }
    },
    {
        "id": 10,
        "code": "M10",
        "title": "Pitch Storytelling, Demo Day & Venture Launch",
        "subtitle": "Craft a crisp 10-slide narrative, handle tough Q&A, and transition to SAKEC TBI Pre-Incubation",
        "badge": "Campus Founder",
        "xp_reward": 250,
        "trait": "resilience",
        "policy_anchor": "IIC Demo Day + SAKEC TBI Pre-Incubation Handoff",
        "theory": [
            {
                "heading": "The 10-Slide Narrative Structure (Sequoia / Guy Kawasaki Adapted)",
                "body": "A winning 3–5 minute pitch is a clear story, not a wall of text: (1) Title & 1-line Hook, (2) Real-World Problem & Story, (3) Solution & Live Demo/Prototype, (4) Why Now & Market Size (Bottom-Up SOM), (5) Business Model & INR Pricing, (6) Validation / User Traction, (7) Competitive Moat & IPR, (8) Go-To-Market Plan (First 50 Users), (9) Multidisciplinary Team, (10) 6-Month Pre-Incubation Roadmap & Ask."
            },
            {
                "heading": "Handling Tough Jury & Investor Questions",
                "body": "Mentors and investors test how you think under pressure. Never bluff or argue defensively. Use the 3-step 'Acknowledge → Evidence → Next Experiment' method: 'That's a key risk—our 12 user interviews showed X, and our next 14-day pilot will verify Y.' Honesty + data wins respect instantly."
            },
            {
                "heading": "Your Next Step: SAKEC TBI Pre-Incubation",
                "body": "Completing all 10 modules of the SY Entrepreneurship Development Laboratory equips you with validated discovery insights, a Lean Canvas, a TRL 3–4 prototype plan, unit economics, an IP strategy, and a sharp pitch—everything required to step directly into SAKEC TBI Pre-Incubation."
            }
        ],
        "real_world_examples": [
            {
                "title": "Airbnb's Original 2008 Seed Pitch Deck — Radical Simplicity",
                "story": "Only 10 ultra-clean slides with 1–2 short bullets each: Problem (price/hotels), Solution (book rooms with locals), Market Validation, Market Size, Product screenshots, Business Model (10% commission), and Team."
            },
            {
                "title": "SAKEC TBI Demo Days & InnoVest — From Classroom Pitch to Registered Startup",
                "story": "Multiple SAKEC student teams started with a 3-minute classroom pitch, refined their prototype through TBI mentorship, and incorporated as Private Limited startups while still in college."
            }
        ],
        "gamified_lab": {
            "type": "pitch_arena",
            "title": "Game: 60-Second Elevator Pitch & Q&A Arena",
            "instructions": "Write your crisp 60-second elevator pitch and prepare your strongest answer to the #1 toughest question a jury could ask you.",
            "fields": [
                {"key": "elevator_pitch", "label": "Your 60-Second Elevator Pitch (Problem -> Solution -> Traction -> Ask)", "placeholder": "We help [target] solve [pain] using [solution]. In our pilot with [N] users..."},
                {"key": "live_demo_plan", "label": "What Will You Show Live in 60 Seconds on Demo Day?", "placeholder": "e.g., Live WhatsApp bot demo + ESP32 sensor dashboard"},
                {"key": "toughest_question", "label": "Toughest Question You Expect From Mentors/Jury", "placeholder": "e.g., What if a larger incumbent adds this feature for free?"},
                {"key": "winning_answer", "label": "Your Data-Backed Response (Acknowledge -> Evidence -> Next Test)", "placeholder": "Our interviews showed incumbents ignore Marathi vernacular workflows..."}
            ]
        },
        "mcqs": [
            {
                "q": "What is the #1 rule for designing slides for a 3-minute startup pitch?",
                "options": [
                    "Put 200 words of tiny 10pt text on every slide so you can read off the screen",
                    "Keep slides visual and scannable (1 core message per slide, big visuals/demo) while you tell the story",
                    "Spend 2 minutes on your college introduction before mentioning the problem",
                    "Skip the live prototype demo entirely"
                ],
                "answer": 1,
                "explanation": "Juries listen to you and scan visuals; dense text slides lose attention within 15 seconds."
            },
            {
                "q": "A jury member asks a tough question about a regulatory risk you haven't fully researched yet. What is the BEST response?",
                "options": [
                    "Make up a fake regulation number on the spot",
                    "Argue that regulations don't apply to student startups",
                    "Acknowledge the gap honestly, state what you do know, and commit to checking with the IPR/Legal mentor within 48 hours",
                    "Stay completely silent"
                ],
                "answer": 2,
                "explanation": "Intellectual honesty and coachability are among the top traits incubators and investors evaluate."
            },
            {
                "q": "Which element creates the strongest credibility in a student Pre-Incubation pitch?",
                "options": [
                    "Claiming 'We will be a ₹1,000 Crore company in 2 years'",
                    "Showing real customer interview quotes, a working prototype/MVP demo, and clear next-90-day milestones",
                    "Using 15 animated slide transitions",
                    "Listing 50 buzzwords like Web3, Quantum, and Metaverse"
                ],
                "answer": 1,
                "explanation": "Evidence of real user discovery and a tangible prototype always beats grand unverified claims."
            },
            {
                "q": "What does completing all 10 modules of the SY Entrepreneurship Development Lab prepare you to do next?",
                "options": [
                    "Stop learning about startups forever",
                    "Submit your validated idea to the SAKEC TBI AI Ideation & Pre-Incubation Hub for mentorship and incubation support",
                    "Immediately take a ₹50 Lakh bank loan",
                    "Skip engineering fundamentals"
                ],
                "answer": 1,
                "explanation": "The SY lab builds the exact mindset, validation evidence, and prototype foundation needed for SAKEC TBI Pre-Incubation."
            }
        ],
        "reflection_prompt": "Compare your entrepreneurial mindset today (Module 10) versus Day 1 (Module 1). What is the biggest shift in how you view problems, failure, customers, and building ventures as an SY engineering student—and what concrete action will you take next semester?",
        "sjt": {
            "scenario": "After your Demo Day pitch, a senior industry mentor gives blunt feedback: 'Your tech is impressive, but your target customer won't pay for it—pivot to B2B manufacturing instead.'",
            "options": [
                "Get defensive and argue that the mentor doesn't understand your code.",
                "Thank the mentor, ask 2 clarifying questions about which manufacturing pain point they see, and test that hypothesis with 5 industry calls next week.",
                "Immediately discard everything without testing whether the mentor's B2B hypothesis is true.",
                "Never pitch to industry mentors again."
            ],
            "best": 1,
            "worst": 0,
            "explanation": "Coachable founders separate ego from evidence—listening deeply and testing mentor hypotheses empirically."
        }
    }
]


def get_module(module_id: int):
    for m in MODULES:
        if m["id"] == module_id:
            return m
    return None
