import requests

parameters = {
    "amount": 10,
    "type": "boolean"
}

response = requests.get("https://opentdb.com/api.php", params=parameters)
if response.status_code == 200:
    data = response.json()
    question_data = data["results"]

# question_data = [
# {
# "type": "boolean",
# "difficulty": "medium",
# "category": "Science &amp; Nature",
# "question": "Like with the Neanderthals, Homo sapiens sapiens also interbred with the Denisovans.",
# "correct_answer": "True",
# "incorrect_answers": [
# "False"
# ]
# },
# {
# "type": "boolean",
# "difficulty": "medium",
# "category": "General Knowledge",
# "question": "Sitting for more than three hours a day can cut two years off a person&#039;s life expectancy.",
# "correct_answer": "True",
# "incorrect_answers": [
# "False"
# ]
# },
# {
# "type": "boolean",
# "difficulty": "medium",
# "category": "Science &amp; Nature",
# "question": "Male pandas do handstands while urinating on trees. ",
# "correct_answer": "True",
# "incorrect_answers": [
# "False"
# ]
# },
# {
# "type": "boolean",
# "difficulty": "easy",
# "category": "General Knowledge",
# "question": "All strawberries are red.",
# "correct_answer": "False",
# "incorrect_answers": [
# "True"
# ]
# },
# {
# "type": "boolean",
# "difficulty": "easy",
# "category": "Entertainment: Video Games",
# "question": "In Team Fortress 2, the weapon &quot;Your Eternal Reward&quot; is a reference to the 1992 film Aladdin.",
# "correct_answer": "True",
# "incorrect_answers": [
# "False"
# ]
# },
# {
# "type": "boolean",
# "difficulty": "easy",
# "category": "Animals",
# "question": "The Killer Whale is considered a type of dolphin.",
# "correct_answer": "True",
# "incorrect_answers": [
# "False"
# ]
# },
# {
# "type": "boolean",
# "difficulty": "medium",
# "category": "Entertainment: Video Games",
# "question": "In Monster Hunter Generations, guild style is a type of hunting style.",
# "correct_answer": "True",
# "incorrect_answers": [
# "False"
# ]
# },
# {
# "type": "boolean",
# "difficulty": "easy",
# "category": "General Knowledge",
# "question": "March 10th is also known as Mar10 Day.",
# "correct_answer": "True",
# "incorrect_answers": [
# "False"
# ]
# },
# {
# "type": "boolean",
# "difficulty": "easy",
# "category": "Entertainment: Video Games",
# "question": "In the Super Mario series, the character Pauline is a Princess like Princess Peach.",
# "correct_answer": "False",
# "incorrect_answers": [
# "True"
# ]
# },
# {
# "type": "boolean",
# "difficulty": "easy",
# "category": "Entertainment: Video Games",
# "question": "In &quot;Super Mario 64&quot;, collecting 100 coins on a level will give you a 1-UP.",
# "correct_answer": "False",
# "incorrect_answers": [
# "True"
# ]
# }
# ]