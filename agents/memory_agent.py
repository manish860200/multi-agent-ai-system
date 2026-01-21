# Agent responsible for storing and retrieving past interactions

memory_store = []
# Simple in-memory store (can later be Redis / Vector DB)

def memory_agent(entry):
    # Save information into memory

    memory_store.append(entry)

    return memory_store
