# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load the Nobel Prize dataset
nobel = pd.read_csv('nobel.csv')

# Find the most common gender and birth country
top_gender = nobel['sex'].value_counts().index[0]
top_country = nobel['birth_country'].value_counts().index[0]

print("\nThe gender with the most Nobel laureates is:", top_gender)
print("The most common birth country of Nobel laureates is:", top_country)

# Calculate proportion of USA-born winners per decade
nobel['usa_born_winner'] = nobel['birth_country'] == 'United States of America'
nobel['decade'] = (np.floor(nobel['year'] / 10) * 10).astype(int)
prop_usa_winners = nobel.groupby('decade', as_index=False)['usa_born_winner'].mean()

# Find the decade with the highest proportion of USA-born winners
max_decade_usa = prop_usa_winners[
    prop_usa_winners['usa_born_winner'] == prop_usa_winners['usa_born_winner'].max()
]['decade'].values[0]

print("\nThe decade with the highest proportion of USA-born winners is:", max_decade_usa)

# Plot USA-born winners over time
sns.relplot(x='decade', y='usa_born_winner', data=prop_usa_winners, kind="line")

# Calculate proportion of female winners per decade and category
nobel['female_winner'] = nobel['sex'] == 'Female'
prop_female_winners = nobel.groupby(['decade', 'category'], as_index=False)['female_winner'].mean()

# Find the decade and category with highest proportion of female winners
max_female_decade_category = prop_female_winners[
    prop_female_winners['female_winner'] == prop_female_winners['female_winner'].max()
][['decade', 'category']]

max_female_dict = {
    max_female_decade_category['decade'].values[0]: max_female_decade_category['category'].values[0]
}

print("\nThe highest proportion of female winners was in the decade",
      list(max_female_dict.keys())[0], "in the category", list(max_female_dict.values())[0])

# Plot female winners by category over time
sns.relplot(x='decade', y='female_winner', hue='category', data=prop_female_winners, kind="line")

# Find the first woman to win a Nobel Prize
nobel_women = nobel[nobel['female_winner']]
min_row = nobel_women[nobel_women['year'] == nobel_women['year'].min()]
first_woman_name = min_row['full_name'].values[0]
first_woman_category = min_row['category'].values[0]

print(f"\nThe first woman to win a Nobel Prize was {first_woman_name}, in the category of {first_woman_category}.")

# Identify repeat winners
counts = nobel['full_name'].value_counts()
repeats = counts[counts >= 2].index
repeat_list = list(repeats)

print("\nThe repeat winners are:", repeat_list)
plt.show()