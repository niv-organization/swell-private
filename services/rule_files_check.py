max_retries = 3


def fetch_user(user_id):
    print("fetching", user_id)
    return {"id": user_id, "retries": max_retries}
# retrigger
# retrigger rc2
# retrigger rc2 (gateway was restarting)
