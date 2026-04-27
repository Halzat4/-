import pandas as pd

df = pd.read_csv('data/postupleni.csv')

col = 'ielts'
target = 'Accept'
mean_val = df[col].mean()

count1 = 0
count2 = 0


print(f"Среднее значение {col}: {mean_val:.2f}\n")

for index, row in df.iterrows():
	val = row[col]
	status = row[target]

	if val > mean_val:
		if status == 1:
			count1 += 1
		else:
			count2 += 1
	elif val < mean_val:
		if status == 1:
			count2 += 1
		else:
			count1 += 1

print("Итоговые показатели:")
print(f"Угадал: {count1}")
print(f"Неугадал: {count2}")
