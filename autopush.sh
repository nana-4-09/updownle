git add .
read -p "Message for commit" message
git commit -m "$message"
git push -u origin HEAD