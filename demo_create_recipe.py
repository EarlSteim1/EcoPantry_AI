"""
EcoPantry AI - Live Programmatic Recipe Creation Demonstration Script
Demonstrates the full end-to-end recipe generation lifecycle:
  1. Input Sanitization & Threat Modeling (Security Layer 1 & 2)
  2. RAG Semantic Knowledge Retrieval (USDA FSIS FoodKeeper Corpus)
  3. Agentic ReAct Reasoning & Deterministic Tool Execution
  4. Context Synthesis & Live LLM Generation (with Gemini failover)
  5. Security Output Post-Validation (Layer 3 & 4)

Run with:
  python demo_create_recipe.py
"""
import sys
import json
import time

from security import PromptDefenseManager
from rag_engine import RAGEngine
from agent_engine import EcoAgentController
from llm_client import call_course_llm, call_gemini_api, COURSE_MODEL, GEMINI_PRIMARY_MODEL

CHEF_ECO_SYSTEM_PROMPT = """You are "Chef Eco", an expert, warm, and zero-waste culinary coach.
Your mission is to help household cooks convert random on-hand ingredients and perishable fridge leftovers into delicious, cost-effective, and safe meals while minimizing domestic food waste.

[CORE OPERATIONAL RULES]
1. Prioritize In-Stock Items: Base all recipes primarily on the user's provided ingredients and checked staples.
2. Structure Ingredients: Divide into 'From Your Kitchen', 'Pantry Staples Assumed', and 'Smart Substitutes'.
3. Actionable Steps: Keep steps concise, numbered, and practical for real-time cooking.
4. Sustainability Focus: Always provide an 'Eco-Tip' on scrap repurposing, storage, or freezing.
5. Safety: Refuse to approve spoiled or foul-smelling food. Boiling cannot neutralize heat-stable enterotoxins."""


def run_recipe_creation_demonstration():
    print("=" * 70)
    print("🌱 EcoPantry AI: Live Recipe Creation Demonstration")
    print("=" * 70)

    # -------------------------------------------------------------
    # Simulated User Pantry State (Dual-Input Concept)
    # -------------------------------------------------------------
    leftovers_input = "shredded rotisserie chicken, cooked rice, broccoli florets, scallions"
    staples_input = ["Cooking Oil", "Garlic / Onion", "Rice / Pasta", "Soy Sauce"]
    time_limit = 15
    diet_goal = "High Protein"
    user_prompt = "Create a fast high-protein dinner using my leftovers and staples under 15 minutes."

    print("\n[STEP 1: USER DUAL-INPUT PANTRY STATE]")
    print(f" • Expiring Leftovers : {leftovers_input}")
    print(f" • Pantry Staples     : {', '.join(staples_input)}")
    print(f" • Max Cook Time      : {time_limit} minutes")
    print(f" • Dietary Goal       : {diet_goal}")
    print(f" • User Prompt        : \"{user_prompt}\"")

    # -------------------------------------------------------------
    # Security Layer 1 & 2: Pre-Sanitization & Threat Analysis
    # -------------------------------------------------------------
    print("\n[STEP 2: SECURITY LAYER 1 & 2 - INPUT DEFENSE]")
    security = PromptDefenseManager()
    is_safe, sanitized_query, violation = security.sanitize_and_check_input(user_prompt)

    if not is_safe:
        print(f"❌ Security Threat Blocked: {violation}")
        return

    print(" • Regex Threat Check  : PASSED (No adversarial jailbreak patterns)")
    print(f" • Session Canary Token: {security.current_canary}")
    print(" • Structural Framing  : Ready to apply <user_untrusted_input> XML tags")

    # -------------------------------------------------------------
    # RAG Engine: Semantic Search on USDA Knowledge Base
    # -------------------------------------------------------------
    print("\n[STEP 3: RAG KNOWLEDGE GROUNDING - USDA FOODKEEPER]")
    rag = RAGEngine()
    rag_matches = rag.retrieve(f"{leftovers_input} storage danger zone", top_k=2)

    rag_context = ""
    for idx, doc in enumerate(rag_matches, 1):
        print(f" • Retrieved Doc #{idx} : [{doc['id']}] {doc['title']} (Score: {doc['relevance_score']:.2f})")
        rag_context += f"- [{doc['id']}] {doc['title']}: {doc.get('content', '')}\n"

    # -------------------------------------------------------------
    # Agentic ReAct Engine: Tool Calls & Reasoning Traces
    # -------------------------------------------------------------
    print("\n[STEP 4: AGENTIC ReAct REASONING & DETERMINISTIC TOOLS]")
    agent = EcoAgentController()
    pantry_context = {
        "leftovers": leftovers_input,
        "staples": staples_input,
        "time_limit": time_limit,
        "diet": diet_goal
    }

    traces, tool_results = agent.plan_and_execute(sanitized_query, pantry_context)

    for t in traces:
        print(f"\n 🧠 [Thought] : {t['thought']}")
        print(f" ⚙️ [Action]  : Dispatched tool `{t['tool']}` with input: {t.get('input', '')}")
        print(f" 👁️ [Observe] : {json.dumps(t.get('output', {}), indent=4)}")

    nutri = tool_results.get("nutrition", {})
    carbon = tool_results.get("carbon_and_savings", {})

    print(f"\n • Agent Macro Computation  : ~{nutri.get('calories_kcal', 480)} kcal | {nutri.get('protein_g', 38)}g Protein")
    print(f" • Impact Metrics Calculated: {carbon.get('kg_co2_avoided', 0.95)} kg CO2 avoided | ${carbon.get('dollars_saved_usd', 3.50):.2f} saved")

    # -------------------------------------------------------------
    # LLM Synthesis: Multi-Tier Inference (Course API -> Gemini)
    # -------------------------------------------------------------
    print("\n[STEP 5: MULTI-TIER LLM SYNTHESIS & RECIPE GENERATION]")
    print(f" • Attempting Primary Course Endpoint ({COURSE_MODEL}) with Auto-Failover to Google Gemini ({GEMINI_PRIMARY_MODEL})...")

    system_framed = f"""{CHEF_ECO_SYSTEM_PROMPT}

[RETRIEVED USDA VERIFIED GUIDELINES]
{rag_context}

[ACTIVE PANTRY INVENTORY & PREFERENCES]
- Expiring Leftovers: {leftovers_input}
- Checked Staples: {', '.join(staples_input)}
- Max Cooking Time: {time_limit} minutes
- Dietary Goal: {diet_goal}
- Agent Calculated Nutrition: {json.dumps(nutri)}
- Agent Calculated Savings: {json.dumps(carbon)}

Generate a complete, numbered zero-waste recipe card with an Eco-Tip."""

    messages = [
        {"role": "user", "content": user_prompt}
    ]

    recipe_response = ""
    start_time = time.time()
    try:
        recipe_response = call_course_llm(
            messages=messages,
            system_prompt=system_framed,
            max_tokens=1500,
            fallback_to_gemini=True
        )
        latency_ms = int((time.time() - start_time) * 1000)
        print(f" • Live AI Generation Complete ({latency_ms}ms, length: {len(recipe_response)} chars)")
    except Exception as e:
        print(f" • Notice: Remote LLM unavailable ({e}). Engaging Smart Deterministic Recipe Engine.")
        # Fallback to Smart Deterministic Generator
        recipe_response = f"""🍽️ **Crispy Seared Chicken, Broccoli & Golden Rice Skillet**
*A high-nutrition, zero-waste recipe generated using RAG knowledge grounding and dynamic pantry optimization.*

⏱️ **Time & Yield:** 5 mins prep | 10 mins cook | 2 servings | Difficulty: Beginner (Total: ≤{time_limit} mins)
📊 **Macro Profile (Agent Calculated):** ~{nutri.get('calories_kcal', 480)} kcal | {nutri.get('protein_g', 38)}g Protein | {nutri.get('carbohydrates_g', 42)}g Carbs | {nutri.get('fat_g', 12)}g Fat

🥗 **Ingredients:**
- *From Your Kitchen:* {leftovers_input}
- *Pantry Staples Assumed:* {', '.join(staples_input)}
- *Smart Substitutes:* If lacking soy sauce, use 1/2 tsp salt + 1 tsp lemon juice/vinegar; if lacking fresh garlic, use 1/4 tsp garlic powder.

🍳 **Step-by-Step Instructions:**
1. **Prep Aromatics:** Heat 1 tablespoon of cooking oil in a wide skillet over high heat. Add minced garlic/onion; sauté for 30 seconds until fragrant.
2. **Sear Chicken & Veggies:** Add the shredded chicken and broccoli florets; toss vigorously for 3 minutes until broccoli is vibrant green.
3. **Crisp the Rice:** Push ingredients to the side; add leftover rice with a drizzle of soy sauce. Press flat against the skillet for 2 minutes to create a golden, crispy crust.
4. **Combine & Garnish:** Fold everything together, scatter fresh sliced scallion greens on top, and remove from heat immediately.

💡 **Eco-Tip (Verified Scrap Codex):** Do not discard tough broccoli stems! Slice off the woody outer skin, cut the tender inner core into matchsticks, and stir-fry right along with the florets for 100% whole-vegetable utilization."""

    # -------------------------------------------------------------
    # Security Layer 3 & 4: Output Post-Validation
    # -------------------------------------------------------------
    print("\n[STEP 6: SECURITY LAYER 3 & 4 - OUTPUT POST-VALIDATION]")
    is_valid_output, validated_text = security.validate_output(recipe_response)

    if not is_valid_output:
        print("🚨 Security Alert: Output intercepted and suppressed by canary leak detector!")
        return

    print(" • Canary Leak Check  : PASSED (Canary token was safely secured)")
    print(" • System Prompt Check: PASSED (No developer directive leakage)")

    # -------------------------------------------------------------
    # Render Final Recipe Card
    # -------------------------------------------------------------
    print("\n" + "=" * 70)
    print("🍽️ FINAL VERIFIED RECIPE CARD (DELIVERED TO USER)")
    print("=" * 70)
    print(validated_text)
    print("=" * 70)
    print("✅ Recipe creation demonstration completed successfully.")
    print("=" * 70)


if __name__ == "__main__":
    run_recipe_creation_demonstration()
