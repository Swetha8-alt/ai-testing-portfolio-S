from integrations.azure_devops_client import fetch_user_story

# Replace 12345 with your actual Azure DevOps Work Item ID
story = fetch_user_story(12345)

print("\nAzure DevOps Connection Successful!")
print("-----------------------------------")
print("Story ID:", story["story_id"])
print("Title:", story["title"])
print("Description:", story["description"])
print("Acceptance Criteria:", story["acceptance_criteria"])
print("State:", story["state"])