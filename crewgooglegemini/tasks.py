from crewai import Task
from tools import tool
from agents import news_researcher, news_writer

# research task

research_task = Task(
    description=(
        'Conduct in-depth research on emerging technologies in the field of {topic}. '
        'Gather relevant data, analyze trends, and identify key innovations that have the potential to impact.'
        ' Compile your findings into a comprehensive report.'
    ),
    expected_output='a comprehensive 3 paragraphs report on emerging technologies in {topic}.',
    tools = [tool],
    agent = news_researcher
)

# writing task with language model configuration

write_task = Task(
    description=(
        'Write an engaging and informative news article about the latest advancements in {topic}. '
        'Incorporate the research findings provided by the researcher agent to create a compelling narrative. '
        'Ensure that the article is well-structured, easy to understand, and captures the interest of the target audience.'
    ),
    expected_output='a well-written news 4 paragraph article consisting of the latest advancements in {topic} formatted in markdown.',
    tools = [tool],
    agent = news_writer,
    async_execution = False,
    output_file = 'new-blog-post.md'

)

