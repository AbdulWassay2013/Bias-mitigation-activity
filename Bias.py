from Groq import generate_response

def bias_mitigation_activity():
    print("\n Bias Mitigation Activity")
    prompt = input("Enter A prompt to explore bias ").strip()
    if not prompt:
        print("Pleas enter  a prompt to run the activity")
        return
    initial_response = generate_response(prompt,temperature = 0.3,max_tokens = 1024)
    print(f"\n Initial response: {initial_response}")
    modified_prompt = input("modify the prompt to make it  more neutral").strip()
    if modified_prompt:
        modified_response = generate_response(modified_prompt,temperature = 0.3,max_tokens = 1024)
        print(f"\nmodified AI response:  {modified_response}")
    else:
        print("No modified prompt entered skipping neutral response")
def token_limit_activity():
    print("\n token limit activity")
    long_prompt = input("enter a  long prompt: ").strip()
    if long_prompt:
        long_response = generate_response(long_prompt,temperature = 0.3,max_tokens = 1024)
        preview = (long_response[:500] + "...")if len(long_response )> 500 else long_response
        print(f"\n response to long prompt: {preview}")
    else:
        print("no Long prompt entered") 
    short_prompt = input("now condense the prompt to be more concise").strip()
    if short_prompt:
        short_response = generate_response(short_prompt,temperature = 0.3,max_tokens = 1024)
        print(f"\n response to short prompt: {short_response}:")
    else:
        print("no short prompt entered")
def run_activity():
    print("\n AI learning activity")
    print("Choose an activity")
    print("1) bias activity")
    print("2) token limit activity")
    choice = input(">").strip()
    if choice  == "1":
        bias_mitigation_activity()
    elif choice == "2":
        token_limit_activity()
    else:
        print("Invalid choice please choose 1 or 2")
if __name__ == "__main__":
    run_activity()