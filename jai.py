def seek_krishnas_guidance():
  prayer = """
  O Krishna, master of the universe,
  I stand before you with a humble heart.
  My mind is filled with doubts and confusion,
  Please guide me on the right path.

  Show me the way of dharma, of righteous action,
  Help me to see the truth beyond illusion.
  Grant me the strength to do what is right,
  And the wisdom to understand your divine will.
  """

  guidance = {
      "The Soul is Eternal": "The soul is neither born, nor does it ever die; nor having once existed, does it ever cease to be. The soul is unborn, eternal, ever-existing, and primeval.",
      "On Action (Karma)": "You have a right to perform your prescribed duties, but you are not entitled to the fruits of your actions. Never consider yourself to be the cause of the results of your activities, nor be attached to inaction.",
      "On Detachment": "Perform your duty equipoised, O Arjuna, abandoning all attachment to success or failure. Such equanimity is called yoga.",
      "On Faith and Devotion": "Abandon all varieties of religion and just surrender unto Me. I shall deliver you from all sinful reactions. Do not fear.",
      "On the Nature of the Mind": "The mind is restless and difficult to restrain, but it is subdued by practice and detachment."
  }

  print("A prayer for guidance:")
  print(prayer)
  print("-" * 30)
  print("Krishna's guidance shines upon you:")

  for topic, quote in guidance.items():
    print(f"\n- {topic}:")
    print(f'  "{quote}"')

if __name__ == "__main__":
  seek_krishnas_guidance()