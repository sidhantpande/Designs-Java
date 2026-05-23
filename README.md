# Designs-Java 🎨

[![Java CI](https://github.com/sidhantpande/Designs-Java/workflows/Java%20CI/badge.svg)](https://github.com/sidhantpande/Designs-Java/actions/workflows/maven-ci.yml)
[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE.md)

Welcome to **Designs-Java**! This repository is a comprehensive collection of standard software design patterns implemented using modern Java. It serves as a practical learning resource and reference guide for developers looking to understand how to solve common design problems efficiently and elegantly.

## 🚀 Introduction

Design patterns are formalized, battle-tested solutions to recurring problems in software engineering. By utilizing design patterns, developers can:
- Speed up the development process by using proven paradigms.
- Prevent subtle issues that can cause major systemic problems.
- Improve code readability, maintainability, and communication among developers.

This project implements a wide array of patterns ranging from the classic Gang of Four (GoF) patterns to modern architectural paradigms—all written in **Java 21**.

## 🛠️ Prerequisites

To build and run the patterns locally, you will need:
- **Java Development Kit (JDK) 21** or higher
- **Apache Maven** (for dependency management and building)

## ⚙️ Getting Started

To explore the patterns and build the project locally, run the following commands:

```bash
# Clone the repository
git clone https://github.com/sidhantpande/Designs-Java.git

# Navigate into the project directory
cd Designs-Java

# Compile the project and run tests
mvn clean install
```

## 🧩 Exploring the Patterns

The patterns in this repository are divided into independent Maven modules. You can navigate into any pattern directory (e.g., `/abstract-factory`, `/builder`, `/strategy`) to find:
- **`src/main/java`**: The core Java implementation and an `App.java` demonstrating its usage.
- **`src/test/java`**: JUnit 5 tests verifying the pattern's behavior.
- **`README.md`**: Detailed documentation covering the pattern's intent, applicability, and real-world examples.

### Pattern Categories

1. **Creational Patterns**: Deal with object creation mechanisms, trying to create objects in a manner suitable to the situation.
2. **Structural Patterns**: Deal with object composition and typically identify simple ways to realize relationships between entities.
3. **Behavioral Patterns**: Focus on communication between objects, how objects interact, and how responsibilities are distributed.

## 📝 License

This project is open-source and available under the terms of the **MIT License**.

Copyright (c) 2026 Sidhant Pande. See the [LICENSE.md](LICENSE.md) file for more details.

## 👤 Author

**Sidhant Pande**

Feel free to explore the code, learn, and use these patterns in your own architectures!
