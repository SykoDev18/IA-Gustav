'''
	pip install uagents

    Agente que solo manda mensajes cada 2 segundos (revisar el parámetro "context)

'''
from uagents import Agent, Context

agent = Agent(name="Gustavo")


@agent.on_event("startup")
async def introduce_agent(ctx: Context):
    ctx.logger.info(f"Hola, Soy el agente {agent.name} y mi direccion es {agent.address}.")


@agent.on_interval(period=2.0)
async def say_hello(ctx: Context):
    ctx.logger.info("Hola!")


if __name__ == "__main__":
    agent.run()