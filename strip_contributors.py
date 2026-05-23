import re

with open("README.md", "r", encoding="utf-8") as f:
    content = f.read()

# Remove the contributors badge
content = re.sub(r'<!-- ALL-CONTRIBUTORS-BADGE:START.*?ALL-CONTRIBUTORS-BADGE:END -->', '', content, flags=re.DOTALL)

# Remove the contributors list
content = re.sub(r'<!-- ALL-CONTRIBUTORS-LIST:START.*?ALL-CONTRIBUTORS-LIST:END -->', '', content, flags=re.DOTALL)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(content)

print("Contributors stripped from README.md")
