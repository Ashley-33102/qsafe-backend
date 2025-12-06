from db import create_profile, find_all

# Dummy test profile
test_profile = {
    "name": "Test User",
    "age": 22,
    "family": [],
    "camp": "Test-Camp"
}

# Insert test profile
create_profile(test_profile)

# Fetch all profiles to confirm DB works
profiles = find_all()
print("Profiles in database:")
for p in profiles:
    print(p)