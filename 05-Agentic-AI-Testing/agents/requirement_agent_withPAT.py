from integrations.azure_devops_client import fetch_user_story
from langchain_ollama import ChatOllama   
#Need to install langchain_ollama package using pip install requests python-dotenv langchain-ollama pydantic


def requirement_agent(work_item_id):

    # Step 1: Fetch requirement from Azure DevOps
    story = fetch_user_story(work_item_id)

    # Step 2: Prepare requirement information
    requirement = f"""
    User Story ID: {story['story_id']}
    Title: {story['title']}
    Description: {story['description']}
    Acceptance Criteria: {story['acceptance_criteria']}
    """

    # Step 3: Analyze using LLM
    llm = ChatOllama(
        model="llama3.1:8b",
        temperature=0
    )

    prompt = f"""
    You are a Senior QA Requirement Analyst.

    Analyze the following airline baggage requirement.

    Identify:
    1. Business rules
    2. Functional requirements
    3. Positive scenarios
    4. Negative scenarios
    5. Boundary conditions
    6. Missing or ambiguous requirements

    Do not invent business rules.

    Requirement:
    {requirement}
    """

    response = llm.invoke(prompt)

    return {
        "story_id": story["story_id"],
        "title": story["title"],
        "raw_requirement": requirement,
        "analysis": response.content
    }