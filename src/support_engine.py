
from guardrails import check_input, check_output
from escalation import create_ticket
from rag_pipeline import (
    generate_response,
    predict_intent,
    get_retrieval_score
)


def escalate_query(query, reason, intent, confidence):

    ticket = create_ticket(
        query=query,
        reason=reason,
        intent=intent
    )

    return {
        "status": "escalated",
        "intent": intent,
        "confidence": confidence,
        "reason": reason,
        "ticket": ticket,
        "response": (
            "Your concern requires human assistance. "
            "A demo support ticket has been created.\n\n"
            f"Ticket ID: {ticket['ticket_id']}\n"
            f"Priority: {ticket['priority']}\n"
            f"Status: {ticket['status']}"
        )
    }


def process_query(query):

    # Step 1: Input guardrails

    safety = check_input(query)

    if safety["status"] == "blocked":

        return {
            "status": "blocked",
            "intent": None,
            "confidence": None,
            "reason": safety["reason"],
            "response": safety["message"],
            "ticket": None
        }

    # Step 2: Intent classification

    intent, confidence = predict_intent(query)

    # Step 3: Mandatory human escalation

    if (
        safety["status"] == "escalate"
        or (
            intent == "contact_human_agent"
            and confidence >= 0.80
        )
    ):

        return escalate_query(
            query,
            "Human assistance required",
            intent,
            confidence
        )
        # Scope validation

    retrieval_score = get_retrieval_score(query)

    print(
        "Retrieval Similarity:",
        f"{retrieval_score:.2%}"
    )

    if (
       retrieval_score < 0.20
         or (
            confidence < 0.25
            and retrieval_score < 0.35
            )
        ):

        return {
            "status": "out_of_scope",
            "intent": intent,
            "confidence": confidence,
            "reason": "Question outside customer support scope",
            "response": (
                "I am SmartSupport AI, a customer support "
                "assistant for SmartShop. I can help you "
                "with orders, refunds, payments, accounts, "
                "shipping and other SmartShop services."
            ),
            "ticket": None
        }
    # Step 4: RAG response generation

    try:

        result = generate_response(query)

    except Exception:

        return escalate_query(
            query,
            "Response generation unavailable",
            intent,
            confidence
        )

    # Step 5: Output validation

    source_count = sum(
        line.startswith("[Source ")
        for line in result["context"].splitlines()
    )

    validation = check_output(
        result["response"],
        source_count
    )

    if validation["status"] == "blocked":

        return escalate_query(
            query,
            validation["reason"],
            intent,
            confidence
        )

    # Step 6: Return validated response

    return {
        "status": "answered",
        "intent": intent,
        "confidence": confidence,
        "response": result["response"],
        "context": result["context"],
        "reason": None,
        "ticket": None
    }


# Test the integrated system

if __name__ == "__main__":

    print("\nSmartSupport AI - Intelligent Support Engine")
    print("Type 'exit' to stop.")

    while True:

        query = input("\nCustomer: ").strip()

        if query.lower() == "exit":
            break

        try:

            result = process_query(query)

            print("\nStatus:", result["status"])
            print("Intent:", result["intent"])

            if result["confidence"] is not None:

                print(
                    "Confidence:",
                    f"{result['confidence']:.2%}"
                )

            if result["reason"]:
                print("Reason:", result["reason"])

            print("\nSmartSupport AI:")
            print(result["response"])

        except Exception as e:

            print("System Error:", e)
