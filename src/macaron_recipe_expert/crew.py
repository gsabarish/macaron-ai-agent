from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.knowledge.source.pdf_knowledge_source import PDFKnowledgeSource

# Knowledge sources
pdf_source = PDFKnowledgeSource(
    file_paths=["macaron_recipe.pdf"]
)

@CrewBase
class MacaronRecipeExpert():
	"""MacaronRecipeExpert crew"""

	agents_config = 'config/agents.yaml'
	tasks_config = 'config/tasks.yaml'

	@agent
	def macaron_recipe_expert(self) -> Agent:
		return Agent(
			config=self.agents_config['macaron_recipes_expert_agent'],
			verbose=True
		)

	@task
	def answer_question_task(self) -> Task:
		return Task(
			config=self.tasks_config['answer_question_task'],
		)

	@crew
	def crew(self) -> Crew:
		"""Creates the MacaronRecipeExpert crew"""

		return Crew(
			agents=self.agents, # Automatically created by the @agent decorator
			tasks=self.tasks, # Automatically created by the @task decorator
			process=Process.sequential,
			verbose=True,
			knowledge_sources=[
				pdf_source
			],
			embedder={
				"provider": "ollama",
				"config": {
					"model": "nomic-embed-text",
					"base_url": "http://localhost:11434"
				}
			}
		)
