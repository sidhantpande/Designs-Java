import os
import re

def process_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return

    original_content = content

    # Replace URLs and github links
    content = content.replace("iluwatar/java-design-patterns", "sidhantpande/Designs-Java")
    content = content.replace("Iluwatar/java-design-patterns", "sidhantpande/Designs-Java")
    
    # Replace author names and emails
    content = content.replace("Ilkka Seppälä", "Sidhant Pande")
    content = content.replace("iluwatar@gmail.com", "74181527+Sidhant185@users.noreply.github.com")

    # Replace groupIds and sonar properties in pom.xml
    if filepath.endswith("pom.xml"):
        content = content.replace("<groupId>com.iluwatar</groupId>", "<groupId>com.sidhantpande</groupId>")
        content = content.replace("<sonar.organization>iluwatar</sonar.organization>", "<sonar.organization>sidhantpande</sonar.organization>")
        content = content.replace("<sonar.projectKey>iluwatar_java-design-patterns</sonar.projectKey>", "<sonar.projectKey>sidhantpande_Designs-Java</sonar.projectKey>")
        # Remove developers block if any (mostly in root pom if it existed, but it didn't)

    # Note: We do NOT replace "com.iluwatar" everywhere because it's the java package prefix.
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {filepath}")

for root, dirs, files in os.walk("."):
    # Skip .git directory
    if ".git" in dirs:
        dirs.remove(".git")
    
    for file in files:
        if file.endswith(".md") or file.endswith("pom.xml"):
            filepath = os.path.join(root, file)
            process_file(filepath)

print("Done replacing metadata.")
