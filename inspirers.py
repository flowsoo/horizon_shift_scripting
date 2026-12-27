import random

fields = {
    "Explorers of knowledge and the natural world": [
        "Leonardo da Vinci",
        "Alexander von Humboldt",
        "Charles Darwin",
        "Carl Sagan",
        "David Attenborough",
        "Jane Goodall",
        "Jacques Cousteau",
        "Rachel Carson",
        "Albert Einstein",
        "Marie Curie"
    ],

    "Philosophers and thinkers": [
        "Socrates", "Plato", "Aristotle", "Confucius", "Lao Tzu",
        "Marcus Aurelius", "Rumi", "Ibn Sina", "Hannah Arendt",
        "Bertrand Russell"
    ],

    "Spiritual and moral teachers": [
        "Jesus Christ", "Gautama Buddha", "Muhammad", "Mahatma Gandhi",
        "Martin Luther King Jr.", "Mother Teresa", "Francis of Assisi",
        "Nelson Mandela", "Desmond Tutu", "Dalai Lama"
    ],

    "Humanitarians and champions of humanity": [
        "Florence Nightingale", "Albert Schweitzer", "Oskar Schindler",
        "Harriet Tubman", "Frederick Douglass", "Eleanor Roosevelt",
        "Raoul Wallenberg", "Abdul Sattar Edhi", "Wangari Maathai",
        "Malala Yousafzai"
    ],

    "Artists, writers and creators": [
        "William Shakespeare", "Johann Wolfgang von Goethe",
        "Ludwig van Beethoven", "Johann Sebastian Bach",
        "Wolfgang Amadeus Mozart", "Vincent van Gogh", "Michelangelo",
        "Frida Kahlo", "Rabindranath Tagore", "Fyodor Dostoevsky"
    ],

    "Scientific pioneers and inventors": [
        "Galileo Galilei", "Isaac Newton", "Nikola Tesla",
        "Ada Lovelace", "Alan Turing", "Katherine Johnson",
        "Rosalind Franklin", "Louis Pasteur", "Jonas Salk", "Tu Youyou"
    ],

    "Explorers and adventurers": [
        "Ernest Shackleton", "Roald Amundsen", "Ibn Battuta",
        "Marco Polo", "Jacques Piccard", "Edmund Hillary",
        "Tenzing Norgay", "Amelia Earhart", "Neil Armstrong",
        "Sacagawea"
    ],

    "Champions of freedom and justice": [
        "Abraham Lincoln", "Rosa Parks", "Emmeline Pankhurst",
        "Vaclav Havel", "Aung San Suu Kyi", "Lech Walesa",
        "Cesar Chavez", "Simone de Beauvoir", "Frederick Sanger",
        "Emperor Ashoka"
    ],

    "Naturalists, conservationists and defenders of the planet": [
        "John Muir", "Aldo Leopold", "E. O. Wilson", "Dian Fossey",
        "Birutė Galdikas", "Sylvia Earle", "Walt Disney",
        "Gerald Durrell", "George Schaller", "Wangari Maathai"
    ],

    "Modern inspirers": [
        "Viktor Frankl", "Helen Keller", "Anne Frank",
        "Stephen Hawking", "Maya Angelou", "Desmond Morris",
        "Richard Feynman", "Johan Rockström", "Paul Farmer",
        "Thich Nhat Hanh"
    ]
}

# Randomly select a field
field = random.choice(list(fields.keys()))

# Randomly select a person from that field
person = random.choice(fields[field])

# Display the result
print("\n" + "=" * 50)
print("                 TODAY'S PERSON")
print("=" * 50)
print(f"\n{person}")
print(f"\nField: {field}")
print("\n" + "=" * 50)
