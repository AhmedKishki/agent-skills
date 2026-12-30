# White Box Coding

1. KISS is the first and most important rule: keep it simple (and) stupid - most minimal and most simple approach should be used. Inutuitively written code follows KISS. 
2. All names for signals, events, states, variables and so on must be clear and descriptive.
3. self-documenting code, where names specify what happens, what is used for, what it does. SO minimal comments and documentation inside files is required.
4. Code branching must be kept to the minimum, keeping it easy to see all the logic in one place, not spread out across files or modules or functions.
5. A state machine's implementation needs to be direct and explicit, with clear state transitions, conditions, and so on.
6. Readability and maintainability are the most important design decisions, that the code should be maintainable by an engineer without reliance on ai agents.
7. A design pattern should not be followed at the cost of KISS.
8. A complex design must be justified, the simplest and most minimal solution is the one that should be the baseline.
9. Helpers are meant to abstract away repeating functions, for example unit conversion (from kelvin to celsius).
10. A module must be self-contained, and must provide an api for other modules. The code must be kept modular.
