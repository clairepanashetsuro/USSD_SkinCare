from fastapi import FastAPI, Form, Response
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

appointments = []

@app.post("/")
async def core(
    sessionId: str = Form(...),
    serviceCode: str = Form(...),
    phoneNumber: str = Form(...),
    text: Optional[str] = Form("")
):
    response = "END Connection timeout. Please dial the code again."
    
    try:
        user_inputs = text.split("*") if text else []

        if len(user_inputs) == 0 or user_inputs[0] == "":
            response = (
                "CON Welcome to ClaireNashe GlowUp Skin Care Company!\n"
                "1. Skin Care Routine Guide\n"
                "2. Book A Consultation Spot\n"
                "3. Shop Products\n"
                "4. Track Order\n"
                "5. Find Our Stores\n"
                "6. My Skin Profile\n"
            )

        elif user_inputs[0] == "1":
            if len(user_inputs) == 1:
                response = "CON Select your skin type:\n1. Oily\n2. Dry\n3. Combination\n"
            elif len(user_inputs) == 2:
                skin_choice = user_inputs[1]
                if skin_choice == "1":
                    response = "END Glow Routine for Oily Skin:\n- Foaming Cleanser\n- Niacinamide Serum\n- Oil-Free Gel Moisturizer\n"
                elif skin_choice == "2":
                    response = "END Glow Routine for Dry Skin:\n- Hydrating Cream Cleanser\n- Hyaluronic Acid\n- Ceramide Rich Cream\n"
                elif skin_choice == "3":
                    response = "END Glow Routine for Combination Skin:\n- Gentle Cleansing Gel\n- Balancing Toner\n- Lightweight Lotion\n"
                else:
                    response = "END Invalid selection. Please try again."
            else:
                response = "END Session error. Invalid input path."

        elif user_inputs[0] == "2":
            if len(user_inputs) == 1:
                response = "CON Enter preferred date (e.g. 25th May):\n"
            elif len(user_inputs) == 2:
                chosen_date = user_inputs[1]
                appointments.append({"phone": phoneNumber, "date": chosen_date})
                response = f"END Thank you! Your consultation for {chosen_date} has been booked. We will Send a SMS confirmation shortly."
            else:
                response = "END Session error. Invalid booking path."

        elif user_inputs[0] == "3":
            if len(user_inputs) == 1:
                response = "CON Shop Categories:\n1. Cleansers :KES 1200\n2. Serums :KES 2500\n3. Moisturizers :KES 1800\n \n4.Sun Screen: KES 5000"
            elif len(user_inputs) == 2:
                prod_choice = user_inputs[1]
                if prod_choice in ["1", "2", "3","4"]:
                    response = "END Order received! You will pay on delivery for your order."
                else:
                    response = "END Invalid selection."
            else:
                response = "END Session error. Invalid shopping path."

        elif user_inputs[0] == "4":
            if len(user_inputs) == 1:
                response = "CON Enter your 4-digit Order ID:\n"
            elif len(user_inputs) == 2:
                order_id = user_inputs[1]
                response = f"END Order #{order_id} is currently processed and out for delivery via our courier."
            else:
                response = "END Session error. Invalid tracking path."

        elif user_inputs[0] == "5":
            
            response = "END Visit ClaireNashe GlowUp at:\n1. Sam Levy - Shop 34 \n2.Joina City Mall - Shop 104\n"
             

        elif user_inputs[0] == "6":
            if len(user_inputs) == 1:
                response = "CON Update Skin Goal:\n1. Clear Acne\n2. Anti-aging\n3. Brightening\n"
            elif len(user_inputs) == 2:
                goal_mapping = {"1": "Clear Acne", "2": "Anti-aging", "3": "Brightening"}
                user_goal = goal_mapping.get(user_inputs[1], "Skincare")
                response = f"END Profile updated! We will prioritize {user_goal} updates for your number to make your experience with us better # Glowup."
            else:
                response = "END Session error. Invalid profile path."

        else:
            response = "END Option not recognized. Try again."

    except Exception:
        response = "END System error. Please try again shortly."

    return Response(content=response, media_type="text/plain")
