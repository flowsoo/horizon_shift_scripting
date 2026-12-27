import random

categories = {
    "Art as a tool": [
        "Teach people about the world.",
        "Communicate knowledge and information.",
        "Make complex ideas accessible.",
        "Preserve and communicate knowledge.",
        "Bring people together.",
        "Create a sense of community.",
        "Create dialogue between different cultures.",
        "Preserve cultural traditions.",
        "Celebrate shared experiences.",
        "Make invisible social groups visible.",
        "Encourage social participation.",
        "Create solidarity.",
        "Strengthen relationships between people.",
        "Help societies remember their histories.",
        "Preserve memories of political struggles.",
        "Help people find meaning in life.",
        "Express religious beliefs.",
        "Encourage self-expression."
    ],

    "Art as expression": [
        "Help people understand their own emotions.",
        "Give form to feelings that cannot be expressed through words.",
        "Make people feel understood.",
        "Help people imagine alternative possibilities.",
        "Encourage empathy.",
        "Give marginalised communities a voice.",
        "Give visibility to alternative narratives.",
        "Explore the mystery of existence.",
        "Create a sense of wonder.",
        "Help people discover themselves.",
        "Develop creativity.",
        "Encourage experimentation.",
        "Build confidence."
    ],

    "Art as experience": [
        "Make people feel emotions.",
        "Offer comfort during difficult times.",
        "Provide an escape from reality.",
        "Create feelings of joy and pleasure.",
        "Offer a sense of peace and tranquillity.",
        "Make people reconsider what they believe.",
        "Explore questions about human existence.",
        "Create pleasure through sensory experiences.",
        "Surprise people.",
        "Fascinate and captivate.",
        "Create experiences of awe.",
        "Allow people to experience things differently.",
        "Create experiences that are difficult to describe.",
        "Delight people.",
        "Create memorable experiences.",
        "Disrupt people's sense of reality.",
        "Make people uncomfortable.",
        "Confuse people or create uncertainty."
    ],

    "Art as transformation": [
        "Provide emotional release or catharsis.",
        "Help people process grief and loss.",
        "Give people hope.",
        "Help people deal with trauma.",
        "Help people confront their fears.",
        "Provide psychological healing.",
        "Encourage critical thinking.",
        "Challenge people's assumptions.",
        "Expand people's understanding of reality.",
        "Introduce people to unfamiliar perspectives.",
        "Stimulate curiosity.",
        "Encourage questioning.",
        "Develop intellectual sensitivity.",
        "Encourage philosophical reflection.",
        "Develop people's capacity for interpretation.",
        "Help people understand one another.",
        "Create opportunities for collective experiences.",
        "Imagine more just societies.",
        "Create experiences of transcendence.",
        "Encourage spiritual reflection.",
        "Help people confront mortality.",
        "Stimulate the imagination.",
        "Make ordinary things appear extraordinary.",
        "Encourage people to pay attention.",
        "Expand people's sensory awareness.",
        "Offer new ways of seeing.",
        "Expand people's imagination.",
        "Give people a sense of freedom.",
        "Help people develop their individuality.",
        "Encourage personal growth.",
        "Help people discover new possibilities for themselves."
    ],

    "Art as resistance": [
        "Challenge existing power structures.",
        "Criticise political systems.",
        "Expose injustice.",
        "Question social norms.",
        "Encourage political awareness.",
        "Inspire social change.",
        "Resist oppression.",
        "Give people a means of protest.",
        "Challenge dominant ideologies.",
        "Make people aware of inequality.",
        "Empower individuals and communities.",
        "Encourage people to take action.",
        "Make people uncomfortable.",
        "Challenge the very idea of what art is."
    ],

    "Art as beauty": [
        "Provide beauty.",
        "Create pleasure through sensory experiences.",
        "Stimulate the imagination.",
        "Create experiences of awe.",
        "Make ordinary things appear extraordinary.",
        "Delight people.",
        "Make everyday life more meaningful or beautiful."
    ],

    "Art for art's sake": [
        "Exist without having to serve any purpose beyond itself."
    ]
}

# Select a random category
category = random.choice(list(categories.keys()))

# Select a random point within that category
point = random.choice(categories[category])

# Display the result
print("\n" + "=" * 50)
print("          DAILY PRACTICE")
print("=" * 50)

print(f"\nCATEGORY:\n{category}")

print(f"\nPOINT:\n{point}")

print("\n" + "=" * 50)
