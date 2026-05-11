set1 = {3, 4, 5, 3, 3, 3, 4}

set2 = {3, 5, 5, 3}

# set1 = {1, 2, 3}
# set2 = {1, 3}

print(f'{set1 =}')
print(f'{set2 =}')

intersection = []

for ele1 in set1:
    print(f'{ele1 =}')
    for ele2 in set2:
        print(f'{ele2 =}')

        if ele1 in set2:
            print(f'{ele1} in set2')
            intersection.append(ele1)
            continue

intersection = set(intersection)
print(f'{intersection =}')

union = []

# set1 + set2 - intersection

union.extend(set1)
union.extend(set2)
print(f'{union =}')


for val in intersection:
    union.remove(val)
print(f'{union =}')

union = set(union)

# intersection/union

jaccard_sim = len(intersection)/len(union)
print(f'jaccard similarity = {intersection}/{union} = {jaccard_sim}')