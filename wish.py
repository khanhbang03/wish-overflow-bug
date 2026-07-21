class Friendship:

    def greatest_wish(self):
        print("🤔 Thinking of the greatest wish...")

        raise OverflowError(
            "Too much positivity. Conversation has become a comedy."
        )


try:
    Friendship().greatest_wish()
except OverflowError:
    print("😂 Mission failed successfully.")
    print("🎭 Repository downgraded:")
    print("    Super masterpiece ❌")
    print("    Comedy sketch     ✅")
