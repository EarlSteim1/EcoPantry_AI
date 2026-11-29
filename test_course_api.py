"""
Standalone tester for EcoPantry AI LLM Tier Failover (Course API + Google Gemini Fallback).
Run with: python test_course_api.py
"""
import sys
from llm_client import (
    call_course_llm,
    call_gemini_api,
    COURSE_MODEL,
    COURSE_BASE_URL,
    GEMINI_PRIMARY_MODEL,
    GEMINI_KEY_NAME
)

print("=" * 60)
print("🌱 EcoPantry AI - LLM Connectivity & Failover Tester")
print("=" * 60)

test_messages = [
    {"role": "user", "content": "Hello from EcoPantry AI! Give me a 1-sentence zero-waste tip."}
]

# Test 1: Direct Google Gemini API
print(f"\n[Test 1] Testing Direct Google Gemini API ({GEMINI_PRIMARY_MODEL}) via {GEMINI_KEY_NAME}...")
try:
    gemini_resp = call_gemini_api(test_messages, max_tokens=80)
    print("✅ GEMINI DIRECT SUCCESS:")
    print(f"   \"{gemini_resp.strip()}\"")
except Exception as e:
    print(f"❌ Gemini Direct Failed: {e}")

# Test 2: Course Endpoint with Automatic Gemini Fallback
print(f"\n[Test 2] Testing Course LLM Call with Auto-Fallback (Target: {COURSE_MODEL} @ {COURSE_BASE_URL})...")
try:
    failover_resp = call_course_llm(test_messages, max_tokens=80, fallback_to_gemini=True)
    print("✅ FAILOVER RESOLUTION SUCCESS:")
    print(f"   \"{failover_resp.strip()}\"")
except Exception as e:
    print(f"❌ Failover Call Failed: {e}")

print("\n" + "=" * 60)
print("All LLM verification tests completed.")
print("=" * 60)
