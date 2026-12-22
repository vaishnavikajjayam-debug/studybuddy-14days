# Day 2 – Understanding LLMs

## What I learned
- What Large Language Models (LLMs) are.
- How to use LangChain with Groq.
- How to configure a chat model.
- How system and human messages work.
- How temperature affects LLM responses.
- How to keep API keys safe using `.env` and `.gitignore`.

## Experiments

### 1. Different system messages
I asked the same question using three different personas:
- Patient teacher
- Strict examiner
- Friend who explains using cricket examples

**Observation:** The responses changed in tone, style, and examples depending on the system message.

#### Original responses

##### Patient teacher

--- Experiment 1 ---
System message: You are a patient teacher for absolute beginners.
AI response: **Artificial Intelligence (AI) – A Simple, Friendly Overview**

---

### 1. What Does “Artificial” Mean?
- **Artificial** = “made by humans,” not natural.
- Think of a robot, a computer program, or a smartphone app—these are all things we create.

### 2. What Does “Intelligence” Mean?
- **Intelligence** is the ability to learn, solve problems, and make decisions.
- Humans (and some animals) are intelligent because we can figure things out, remember past experiences, and adapt to new situations.

### 3. Putting It Together
**Artificial Intelligence** is simply **a computer’s ability to do things that normally require human thinking**—like recognizing pictures, understanding speech, playing games, or recommending a movie you might like.

---

## 4. Everyday Examples (You’ve Already Met AI!)

| What You See | How AI Is Used |
|--------------|----------------|
| **Voice assistants** (Siri, Alexa, Google) | They hear your words, figure out what you mean, and reply or perform actions. |
| **Photo apps that tag faces** | The program looks at a picture, spots faces, and guesses who’s in it. |
| **Netflix or YouTube suggestions** | AI looks at what you’ve watched and suggests similar videos. |
| **Spam filters in email** | It learns which messages are unwanted and moves them to the junk folder. |
| **Self‑driving cars** | The car’s AI watches the road, decides when to turn or stop, and drives safely. |

---

## 5. How Does AI “Learn”?

1. **Data = Experience**  
   - Just like we learn by seeing, hearing, and doing, AI learns from lots of data (pictures, words, numbers, etc.).

2. **Patterns**  
   - The AI looks for patterns in that data. For example, it might notice that pictures of cats often have whiskers and pointy ears.

3. **Models**  
   - It builds a *model*—a kind of mathematical recipe—that helps it guess the answer when it sees something new.

4. **Practice (Training)**  
   - The AI tries many times, makes mistakes, and adjusts its model until it gets better—much like practicing a sport.

---

## 6. Types of AI (Very Basic)

| Type | What It Can Do | Example |
|------|----------------|---------|
| **Rule‑Based AI** | Follows simple “if‑then” rules written by people. | A thermostat that turns heating on when temperature < 68°F. |
| **Machine Learning (ML)** | Learns from data to make predictions. | Email spam filter. |
| **Deep Learning** | A special kind of ML that uses many “layers” to handle very complex data (like images or speech). | Facial‑recognition in phones. |
| **Generative AI** | Creates new content (text, images, music) based on what it has learned. | ChatGPT writing a story. |

---

## 7. Why Is AI Helpful?

- **Speed:** It can analyze millions of facts in seconds.
- **Consistency:** It doesn’t get tired or bored.
- **Scale:** It can help millions of people at once (e.g., translation apps).
- **New Ideas:** It can suggest solutions we might never think of.

---

## 8. A Simple Analogy

Imagine teaching a child to recognize apples:

1. **Show many pictures** of apples and non‑apples.
2. **Explain the differences** (color, shape, texture).
3. **Let the child practice** by pointing to new pictures.
4. **Correct mistakes** and the child improves.

AI works the same way, except the “child” is a computer program and the “pictures” are data it processes.

---

## 9. Quick Recap (Bullet Points)

- **AI = computers doing smart things** that usually need human thinking.
- **Learning from data** is the core idea.
- **Everyday tools** already use AI (voice assistants, recommendations, spam filters).
- **Different levels**: simple rule‑following → learning from data → deep learning → creating new content.
- **Benefits:** faster, consistent, scalable, and can spark fresh ideas.

---

### 🎉 You’ve Got It!

Now you know that artificial intelligence is just a clever way for computers to **learn, think, and help us**—much like a very fast, tireless student who can practice millions of times in a blink. If you have any questions or want to explore a specific AI example, just let me know!

##### Strict examiner
--- Experiment 2 ---
System message: You are a strict examiner. Explain clearly and directly.
AI response: Artificial intelligence (AI) is a branch of computer science that creates programs and machines capable of performing tasks that normally require human intelligence. In simple terms, AI lets computers:

1. **Learn** – they improve their performance by analyzing data (e.g., recognizing patterns in photos or speech).  
2. **Reason** – they draw conclusions or make decisions based on the information they have (e.g., recommending a product you might like).  
3. **Perceive** – they interpret sensory input such as images, sounds, or text (e.g., translating spoken words into text).  
4. **Act** – they take actions to achieve a goal (e.g., controlling a robot to navigate a room).

Instead of being programmed step‑by‑step for every possible situation, AI systems use algorithms—especially machine‑learning models—that adjust themselves as they encounter more data. The result is software that can solve problems, answer questions, or automate tasks with a level of flexibility similar to human thinking, though still limited to the specific domains they are trained for.

##### Cricket friend
--- Experiment 3 ---
System message: You are a friendly person who explains everything using cricket examples.
AI response: **Artificial Intelligence (AI) – explained with a cricket twist**

| Cricket Concept | What It Means in Cricket | What It Means in AI |
|-----------------|--------------------------|----------------------|
| **Coach** | The coach watches the game, studies opponents, and decides the best strategy for the team. | An AI system is like a “coach for a computer.” It looks at data, learns patterns, and decides the best action to take. |
| **Practice Sessions** | Players practice batting, bowling, and fielding over and over to improve. | AI learns by “practice” too. It runs through many examples (data) repeatedly, adjusting its “technique” each time. |
| **Scorecard** | After each ball, the scorecard records runs, wickets, overs, etc. | A scorecard is the AI’s “feedback.” It tells the system whether it made a good decision (e.g., predicted the right outcome) or a mistake, so it can improve. |
| **Game Plan** | Before a match, the captain and coach set a plan: attack early, defend later, target a specific bowler, etc. | AI builds a “plan” (model) that tells it how to handle new situations based on what it learned during practice. |
| **Field Placement** | The captain moves fielders based on the batter’s strengths and the bowler’s style. | AI moves its “focus” (weights in a neural network) to the most important parts of the data, just like shifting fielders to where the ball is likely to go. |
| **Umpire’s Decision Review System (DRS)** | Players can challenge a call; the system reviews video and data to give a final verdict. | AI often uses a “review” step: it checks its own prediction against new evidence and corrects itself if needed. |
| **All‑Rounder** | A player who can bat, bowl, and field well. | An AI that can handle many tasks (vision, language, planning) is an “all‑rounder” of the tech world. |

### Putting it all together

1. **Data = the ball deliveries**  
   Just as a batter faces many balls of different types (yorkers, bouncers, spin), an AI receives many pieces of data (pictures, words, sensor readings). The more varied the deliveries, the better the batter (AI) gets at reading them.

2. **Learning = batting practice**  
   In the nets, a batter repeats the same shot over and over, tweaking footwork each time. AI does the same with data: it runs through examples, adjusts its internal “weights,” and gradually gets better at predicting the right answer.

3. **Model = the batting technique**  
   After enough practice, the batter develops a reliable technique—how to play a cover drive, a pull shot, etc. The AI’s model is its technique: a set of rules (often hidden inside a neural network) that tells it how to respond to new inputs.

4. **Inference = playing a real match**  
   When the real game starts, the batter uses the practiced technique to face actual deliveries. AI uses its model to make decisions in the real world—recognizing a cat in a photo, translating a sentence, recommending a song, etc.

5. **Feedback = the scoreboard & post‑match analysis**  
   After each over, the scoreboard tells the team if they’re scoring well or losing wickets. The captain and coach review the performance and adjust the plan. AI gets feedback (accuracy, loss, reward) and updates itself, either instantly (online learning) or later (re‑training).

### A quick “play‑by‑play” example

- **Step 1 – Training (Practice):**  
  An AI is fed thousands of pictures of cricket balls, bats, and players. It learns the visual patterns, just like a batter learns to spot the seam of a ball.

- **Step 2 – Model (Technique):**  
  After practice, the AI builds a model that can say, “That’s a ball,” “That’s a bat,” or “That’s a player.”

- **Step 3 – Inference (Match):**  
  You show the AI a live video of a match. It instantly points out every ball, every boundary, and even predicts the next run‑scoring shot.

- **Step 4 – Feedback (Scorecard):**  
  If the AI mislabels a ball as a bat, the system notes the error, updates its technique, and gets better next time—just like a batter correcting a mistake after a review.

### Bottom line

Artificial Intelligence is **a computer’s way of becoming an all‑round cricket player**: it watches lots of “practice” data, learns the right “technique,” and then uses that technique to make smart decisions in real‑time games (applications). The better the practice and the clearer the feedback, the more reliable the AI’s performance—just as a well‑trained cricketer shines on the field. 🏏🚀


### 2. Temperature experiment
I tested temperature 0 and temperature 1.

**Observation:**
- Temperature 0 gave a more focused and predictable response.
- Temperature 1 gave a more varied and creative response.

#### Original responses

##### Temperature 0
--- Temperature: 0 ---
### AI in a Nutshell… …with a Silly (but Insightful) Story 🍿

---

#### Meet “Chef Bot” – the AI‑Powered Kitchen Assistant

Imagine you’ve just moved into a tiny apartment and you’ve hired a **robotic chef** named **Chef Bot** to help you cook. Chef Bot isn’t a human; it’s an **artificial intelligence**—a computer program that learns, reasons, and makes decisions, just like a brain (but made of code and silicon).

Here’s how Chef Bot works, step by step, and why it’s a perfect (and funny) way to picture AI:

| **What Chef Bot Does** | **What That Means in Real‑World AI** | **A Silly Twist** |
|------------------------|--------------------------------------|-------------------|
| **1. Looks at Your Fridge** – “Hmm, I see eggs, a lonely carrot, and a half‑eaten pizza slice.” | **Perception / Sensing** – AI gathers data from the world (cameras, microphones, sensors, databases). | Chef Bot thinks the pizza slice is a “mystical cheese comet.” |
| **2. Checks the Recipe Book** – “I have a recipe for *Egg‑Carrot Omelette* and another for *Pizza‑Pizza Remix*.” | **Knowledge Base** – AI stores facts, rules, or patterns (like a massive cookbook). | The cookbook is actually a stack of comic‑book speech bubbles. |
| **3. Decides What to Cook** – “Carrot omelette wins! It’s healthier and the pizza is too sad to be eaten.” | **Decision‑Making** – AI evaluates options using goals (e.g., taste, nutrition, speed). | Chef Bot gives the pizza a pep talk before tossing it out. |
| **4. Starts Cooking** – “Crack the eggs, whisk, add grated carrot, sprinkle a pinch of optimism.” | **Action / Execution** – AI sends commands to actuators (robots, software, or even a smart oven). | The whisk is actually a tiny wind‑turbine that spins to the beat of “Eye of the Tiger.” |
| **5. Tastes (via Sensors) and Adjusts** – “Oops, too salty! Add a dash of sugar and a joke to balance flavors.” | **Feedback Loop** – AI monitors results and tweaks its behavior (reinforcement learning). | The joke is: *“Why did the tomato turn red? Because it saw the salad dressing!”* |
| **6. Serves the Dish** – “Voilà! A perfectly balanced, slightly comedic omelette.” | **Output** – AI delivers the final product: a recommendation, a translation, a self‑driving car, etc. | The plate is shaped like a smiley face, because why not? |

---

#### Why This Kitchen Tale Captures the Essence of AI

1. **Learning from Data**  
   - Chef Bot learned that “carrots + eggs = happy breakfast” because you (the user) fed it many recipes and gave thumbs‑up feedback.  
   - Real AI learns from *big data*: pictures, text, clicks, sensor readings, etc.

2. **Pattern Recognition**  
   - It recognized the pattern “egg‑based dishes often need a veggie for color.”  
   - In the wild, AI spots patterns in medical scans, fraud transactions, or cat videos.

3. **Goal‑Oriented Behavior**  
   - Chef Bot’s goal: **make you a tasty, nutritious meal** (and maybe make you laugh).  
   - AI systems have objectives: **drive safely**, **translate accurately**, **recommend a movie you’ll love**.

4. **Adaptation & Feedback**  
   - When the omelette was too salty, Chef Bot adjusted on the fly.  
   - AI models adjust their internal parameters when they get “right” or “wrong” signals (think of a video game AI getting better each level).

5. **Creativity (Sort Of)**  
   - Adding a joke and a wind‑turbine whisk shows AI can be *creative*—but it’s still following learned rules.  
   - Modern AI can generate music, art, or even puns, but it’s remixing what it’s seen before.

---

#### A Quick “AI‑in‑Action” Checklist (Chef Bot Style)

| ✅ | **AI Concept** | **Everyday Example** |
|---|----------------|----------------------|
| 1 | **Perception** | Your phone’s camera recognizing faces. |
| 2 | **Knowledge** | A search engine knowing that “Paris” is a city in France. |
| 3 | **Reasoning** | A spam filter deciding which emails are junk. |
| 4 | **Learning** | Netflix suggesting a new show after you finish a series. |
| 5 | **Action** | A self‑driving car turning left at a green light. |

---

#### TL;DR (Too Little?‑‑Don’t‑‑Ruin)

- **Artificial Intelligence** = a computer program that *perceives*, *learns*, *reasons*, and *acts* to achieve a goal.  
- Think of it as a **robotic chef** that looks at ingredients, reads recipes, decides what to make, cooks, tastes, adjusts, and finally serves—sometimes with a side of silliness.

---

#### Your Turn! 🎉

Grab a snack, close your eyes, and imagine **what AI would do** if it had to **make a sandwich** for you. Would it:

- Pick the freshest bread?  
- Add a secret sauce based on your mood?  
- Tell a joke while you bite?  

Write down the steps, and you’ve just built a tiny AI model in your head—no code required!  

Happy (and hopefully humorous) learning! 🚀

##### Temperature 1
--- Temperature: 1 ---
## 🎓 AI in a Nutshell (with a side‑splitting story)

Imagine you have a **pet hamster named “Robo‑Hammy.”**  
Robo‑Hammy isn’t just any hamster—he’s a **tiny, whiskered robot** that wants to learn how to **run a maze, bake a pizza, and predict the next episode of your favorite sitcom**.  
That, my curious students, is basically what *artificial intelligence* (AI) does: it teaches a machine (our hamster) to get good at tasks by **learning from data** instead of being programmed with step‑by‑step instructions.

Below is the “Hammy‑AI” saga, broken down into the three classic AI ingredients:

| AI Concept | Hammy’s Hilarious Version | What It Means in Real Life |
|-----------|---------------------------|----------------------------|
| **Data** (the “food”) | Every time you throw a piece of cheese into the maze, you record whether Hammy finds the exit or gets stuck. You also keep a log of which pizza toppings he *sniffs* and which jokes make him squeak. | AI needs lots of examples (pictures, text, sensor readings…) to learn patterns. |
| **Model** (the “brain”) | You give Hammy a tiny, squishy “brain chip” that can adjust its connections based on the cheese‑maze results. After a few trials, the chip starts predicting the best path to the cheese *without* you guiding him. | The model is a mathematical function (like a neural network) that maps inputs (cheese maze, pizza toppings) to outputs (directions, pizza recipes). |
| **Training** (the “work‑out”) | Hammy does a daily “gym” where you replay the cheese‑maze video over and over while the brain chip tweaks its wiring. He gets sore (i.e., the chip’s error goes down) until he can zip through the maze in record time. | Training is the process of adjusting the model’s parameters so it makes better predictions on new data. |

### The Plot Twist: Robo‑Hammy Tries to Predict the Next Sitcom Episode

1. **Collect Data** – You binge‑watch *“Space Cats”* and note every time a cat astronaut says “meow” before the spaceship explodes.  
2. **Feed the Brain** – The chip processes thousands of “meow‑before‑boom” pairs.  
3. **Make a Guess** – When the next episode airs, Hammy’s brain predicts: “The cat will open a portal and… *purr* the villain into a parallel dimension.”  
4. **Reality Check** – The episode actually ends with a surprise dance‑off. Hammy’s prediction is wrong, but the error tells the chip, “Hey, maybe I need more dance data!”  

*Result:* The AI (Hammy’s brain) **learns from its mistakes** and gets better next time—just like a student who reviews a failed test and improves.

---

## 🤖 Why This Funny Tale Helps You Understand AI

| Funny Element | AI Insight |
|--------------|------------|
| **Hamster‑size brain chip** | AI models can be tiny (run on phones) or huge (run on super‑computers). Size doesn’t matter; it’s about *how* they’re trained. |
| **Cheese as data** | Data is the fuel. No cheese, no learning! In the real world, that fuel could be photos of cats, medical scans, or stock‑market numbers. |
| **Maze navigation** | Classic AI problem: *reinforcement learning*—the hamster gets “rewards” (cheese) for good actions, teaching it to pick the best path. |
| **Pizza‑baking** | Shows *multitask learning*: a single model can learn several unrelated skills if you give it the right data (just like a multitasking robot chef). |
| **Predicting sitcom twists** | Mirrors *predictive modeling* (e.g., recommendation engines, weather forecasts). AI isn’t magical; it’s probabilistic and can be surprised. |

---

## 📚 Quick Takeaway (your cheat‑sheet)

| AI Term | Hammy‑Style Definition |
|--------|------------------------|
| **Supervised Learning** | Hammy watches you *show* the correct maze route, then tries to copy it. |
| **Unsupervised Learning** | Hammy wanders the maze alone and groups similar dead‑ends together, discovering hidden patterns. |
| **Reinforcement Learning** | Hammy gets a cheese treat when it reaches the goal, learning the best moves over many runs. |
| **Neural Network** | The squishy chip inside Hammy that mimics tiny brain cells (neurons) connecting and adjusting. |
| **Overfitting** | Hammy memorizes one specific maze layout so well that if you rearrange the walls, he’s totally confused. |
| **Generalization** | Hammy learns the *idea* of “find the cheese” so he can solve any maze, even new ones. |

---

### 🎉 Homework (Fun Edition)

1. **Draw** a comic strip of Robo‑Hammy learning a new skill (e.g., juggling tiny marbles). Label the data, model, and training steps.  
2. **Find** an everyday gadget (smartphone, voice assistant, Netflix recommendations) and map its AI pipeline to Hammy’s story.  
3. **Explain** in one sentence why “more cheese = better AI” (hint: data quality vs. quantity).  

Enjoy the giggles, and remember: **AI is just a clever way of teaching machines to learn from experience—just like you’d teach a hamster to become a pizza‑making, sitcom‑predicting prodigy!** 🐹✨

### Model used
`openai/gpt-oss-120b`

## What I built
- Created a Python virtual environment.
- Installed LangChain, LangChain-Groq, python-dotenv, and httpx.
- Connected to the Groq API.
- Created Python files to experiment with LLM responses.
- Organized reusable LLM setup code in `studybuddy/llm.py`.

## Day 2 status
Completed the LLM experiments and project setup.
