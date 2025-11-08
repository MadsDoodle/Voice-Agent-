"""
Simple tests to verify components work
Run with: python tests/test_components.py
"""

import sys
sys.path.insert(0, 'src')

from nlu.rules import IntentRecognizer
from skills.browser import BrowserSkill
from skills.os_control import OSControlSkill
from runtime.state import ConversationState


def test_intent_recognition():
    """Test intent pattern matching"""
    print("\n🧪 Testing Intent Recognition...")
    recognizer = IntentRecognizer()
    
    test_cases = [
        ("open google", "open_site"),
        ("search for best laptops", "web_search"),
        ("what time is it", "get_time"),
        ("help", "help"),
        ("exit", "exit"),
        ("play music on spotify", "spotify_play"),
    ]
    
    for text, expected_intent in test_cases:
        result = recognizer.recognize(text)
        if result:
            status = "✅" if result["intent"] == expected_intent else "❌"
            print(f"{status} '{text}' → {result['intent']}")
        else:
            print(f"❌ '{text}' → No match (expected {expected_intent})")
    
    # Test no match
    result = recognizer.recognize("tell me a joke")
    if result is None:
        print("✅ 'tell me a joke' → No match (as expected)")
    else:
        print(f"❌ 'tell me a joke' → Unexpected match: {result}")


def test_conversation_state():
    """Test conversation state management"""
    print("\n🧪 Testing Conversation State...")
    state = ConversationState(max_history=5)
    
    # Add messages
    state.add_user_message("Hello")
    state.add_assistant_message("Hi there!")
    state.add_user_message("Open Google")
    state.add_assistant_message("Opening Google.")
    
    # Check history
    history = state.get_recent_history(n=4)
    if len(history) == 4:
        print("✅ History tracking works")
    else:
        print(f"❌ History has {len(history)} items, expected 4")
    
    # Test last action
    state.set_last_action("opened", "Google")
    last_action = state.get_last_action()
    if last_action["type"] == "opened" and last_action["target"] == "Google":
        print("✅ Last action tracking works")
    else:
        print("❌ Last action tracking failed")
    
    # Test context for LLM
    context = state.get_context_for_llm(n=2)
    if len(context) == 2:
        print("✅ LLM context formatting works")
    else:
        print(f"❌ LLM context has {len(context)} items, expected 2")


def test_os_control():
    """Test OS control features"""
    print("\n🧪 Testing OS Control...")
    os_control = OSControlSkill()
    
    # Test time
    time_response = os_control.get_current_time()
    if "It's" in time_response:
        print(f"✅ Get time works: {time_response}")
    else:
        print("❌ Get time failed")
    
    # Test date
    date_response = os_control.get_current_date()
    if "Today is" in date_response:
        print(f"✅ Get date works: {date_response}")
    else:
        print("❌ Get date failed")
    
    # Test system info
    sys_info = os_control.get_system_info()
    if "running" in sys_info:
        print(f"✅ System info works: {sys_info}")
    else:
        print("❌ System info failed")


def test_help_text():
    """Test help command"""
    print("\n🧪 Testing Help Text...")
    recognizer = IntentRecognizer()
    help_text = recognizer.get_help_text()
    
    if "open websites" in help_text.lower():
        print("✅ Help text available")
        print(f"\nHelp text preview:\n{help_text[:100]}...")
    else:
        print("❌ Help text seems incomplete")


def run_all_tests():
    """Run all component tests"""
    print("="*60)
    print("🧪 Voice Assistant Component Tests")
    print("="*60)
    
    try:
        test_intent_recognition()
        test_conversation_state()
        test_os_control()
        test_help_text()
        
        print("\n" + "="*60)
        print("✅ All component tests completed!")
        print("="*60)
        print("\nReady to run: python src/main.py")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_all_tests()