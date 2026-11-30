# 🍳 EcoPantry AI: Live Recipe Creation Demonstration Script
**A Step-by-Step Presenter's Walkthrough Guide for Capstone Demonstrations & Live Demos**

---

## 🎯 Demonstration Objective
Showcase to the audience/evaluator how **EcoPantry AI** generates an authoritative, personalized, zero-waste recipe using its **Dual-Input Architecture**, **RAG Knowledge Grounding**, **Agentic ReAct Tools**, and **Google Gemini Failover**.

* **Target Demonstration Time:** 2 to 3 minutes
* **Prerequisites:** Streamlit app running locally (`python -m streamlit run app.py`) at `http://localhost:8501`.

---

## 📋 Pre-Demo Setup (Before Calling on Screen)

1. Open your browser to `http://localhost:8501`.
2. Ensure the sidebar is expanded:
   - **Inference Engine:** Select `Course API (gpt-6-luna @ aiki-labs)` *(demonstrates live failover to Google Gemini)* or `Google Gemini API`.
3. Clear chat history if needed by clicking **🧹 Clear Conversation**.

---

## 🎬 Turn-by-Turn Demonstration Guide

### Step 1: Set the Stage & Introduce the Scenario (30 Seconds)

**Presenter Stage Direction:**  
*Stand by the screen, point to the sidebar, and set a relatable real-world culinary problem.*

> **Spoken Dialogue:**  
> *"Imagine it's 6:30 PM on a Thursday. You open your refrigerator, exhausted after work or class. You have half a roast chicken from two days ago, leftover white rice, some broccoli florets starting to look limp, and scallions.*
>
> *Normally, people experience 'fridge fatigue' and order expensive takeout, letting these ingredients rot in the trash. When people try to use generic chatbots like ChatGPT, they have to type long prompts explaining what oils they have, their dietary goals, and time limits.*
>
> *Let's see how EcoPantry AI solves this with our Dual-Input Architecture."*

---

### Step 2: Configure the Sidebar Form Inputs (30 Seconds)

**Presenter Stage Direction:**  
*Click and fill in the controls live on screen as you speak.*

1. **Staples On Hand:**
   - Check `Cooking Oil`
   - Check `Garlic / Onion`
   - Check `Rice / Pasta`
   - Check `Soy Sauce`
2. **Fridge Leftovers to Rescue:**
   - Type or paste: `shredded rotisserie chicken, cooked rice, broccoli florets, scallions`
3. **Cooking Constraints:**
   - Drag **Max Cooking Time** to `15 mins`.
   - Set **Dietary Focus** to `High Protein`.

> **Spoken Dialogue:**  
> *"In less than five seconds, I’ve locked in my kitchen state: my staples, my leftovers, a strict 15-minute time ceiling, and a high-protein goal. Now, I don't need to re-type any of this into the chat—it's automatically bound to the session context."*

---

### Step 3: Trigger Recipe Generation (15 Seconds)

**Presenter Stage Direction:**  
*Click the chat bar or click the quick starter button.*

* **Action:** In the chat input at the bottom, type:
  ```text
  Create a quick zero-waste dinner with my ingredients, and show me the nutrition breakdown and storage safety.
  ```
* **Press Enter.**

> **Spoken Dialogue:**  
> *"I press Enter. While the recipe renders, notice what's happening under the hood: our pipeline runs regex sanitization, queries USDA safety guidelines via RAG, and invokes our agentic ReAct tools."*

---

### Step 4: Spotlight the Agentic Reasoning & RAG Grounding (45 Seconds)

**Presenter Stage Direction:**  
*Click on the collapsible **"🔍 Agent Reasoning & Tool Calls (ReAct)"** expander right above the generated recipe.*

*Point to the tool trace cards on screen:*

> **Spoken Dialogue:**  
> *"Look inside our ReAct controller. The model didn't just guess or hallucinate numbers:
> 1. **Tool 1 (`calculate_nutrition`):** Deterministically computed the meal profile—approximately 480 calories and 38 grams of protein, hitting our High Protein target.
> 2. **Tool 2 (`calculate_carbon_and_savings`):** Quantified our impact—diverting this 0.45 kg of food from the landfill avoided 0.95 kg of CO₂ equivalent and saved roughly $3.50.
> 3. **Tool 3 (`check_food_shelf_life`):** Pulled the USDA FoodKeeper rule: cooked poultry must be consumed within 3 to 4 days when held below 40°F.
>
> All of this verified data was fed directly into our LLM prompt before generating the final card."*

---

### Step 5: Walk Through the Generated Recipe Card (45 Seconds)

**Presenter Stage Direction:**  
*Scroll down through the freshly rendered recipe card to highlight its structure and completeness.*

*Point out each structured section:*
1. **Title & Timing:** e.g., *"15-Minute Crisped Chicken & Broccoli Skillet Rice" (Prep: 5m | Cook: 10m ≤ 15m limit)*
2. **Macro Profile:** Shows the Agent-calculated calories and protein.
3. **Structured Ingredients:**
   - *From Your Kitchen:* Chicken, rice, broccoli, scallions
   - *Pantry Staples Assumed:* Cooking oil, garlic, soy sauce
   - *Smart Substitutes:* If lacking soy sauce, use salt and vinegar; if lacking scallions, use yellow onion.
4. **Actionable Steps:** Numbered, clear culinary techniques (e.g., flash-searing chicken, tossing broccoli, crisping rice).
5. **The Eco-Tip (Scrap Codex):** How to peel and dice broccoli stalks or save scallion roots to regrow in water on a windowsill.

> **Spoken Dialogue:**  
> *"Here is the complete recipe output. Notice three production details:
> - First, it strictly respected our 15-minute time limit.
> - Second, it divided the ingredients into what we actually own versus assumed staples, preventing any surprise grocery trips.
> - Third, look at the Eco-Tip at the bottom: it instructs the cook not to discard the broccoli stems, but to slice and sauté them, achieving true zero-waste cooking.
> - And notice that the generation never cuts off mid-sentence—our token buffer delivers the complete, polished card."*

---

### Step 6: Highlight Sustainability Scorecard & Export (20 Seconds)

**Presenter Stage Direction:**  
*Point to the left sidebar sustainability metrics, then point to the top-right export button.*

> **Spoken Dialogue:**  
> *"Finally, look at the sidebar: our live Sustainability Scorecard automatically incremented our rescued meals, carbon offset, and dollars saved.
> 
> The cook can now click **📥 Export Session (.md)** at the top right to download this recipe as a clean Markdown card to take straight to the kitchen stove or share with housemates.
>
> That is end-to-end zero-waste recipe creation in under two minutes."*

---

## 💡 Quick Defense & Q&A Tips for this Demonstration

| Possible Evaluator Question | Recommended Response |
| :--- | :--- |
| **"What if the ingredients entered are already spoiled?"** | *"Our safety layer catches keywords like 'slimy', 'sour', or 'smells gray' and triggers an immediate USDA FSIS refusal, warning that boiling cannot kill heat-stable toxins."* |
| **"Where do the nutrition and carbon numbers come from?"** | *"They are calculated by deterministic Python functions in `agent_engine.py` using empirical EPA WARM food waste conversion factors and standard USDA reference tables—not hallucinated by the LLM."* |
| **"What happens if your primary API key runs out of quota?"** | *"Our `llm_client.py` has a 3-tier architecture: it automatically falls back from the course endpoint to Google Gemini Flash, and if offline, to our Smart Deterministic Recipe Engine so the user always receives a valid recipe."* |
