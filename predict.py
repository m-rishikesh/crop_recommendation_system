import pandas as pd
import numpy as np
import pickle
import gzip

with gzip.open('crop_classification_model.pkl.gz','rb')as f:
    model = pickle.load(f)

with gzip.open('yield_prediction_model.pkl.gz','rb') as f:
    ypm = pickle.load(f)
crop_dict = {
    'rice': 1,
    'maize': 2,
    'jute': 3,
    'cotton': 4,
    'coconut': 5,
    'papaya': 6,
    'orange': 7,
    'apple': 8,
    'muskmelon': 9,
    'watermelon': 10,
    'grapes': 11,
    'mango': 12,
    'banana': 13,
    'pomegranate': 14,
    'lentil': 15,
    'blackgram': 16,
    'mungbean': 17,
    'mothbeans': 18,
    'pigeonpeas': 19,
    'kidneybeans': 20,
    'chickpea': 21,
    'coffee': 22
}
def classification_crop_model(N,P,K,temp,humid,ph,rainfall):
    raw_data = [N, P, K, temp, humid, ph, rainfall]
    feature_names = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']
    input_df = pd.DataFrame([raw_data], columns=feature_names)

    prediction_prob = model.predict_proba(input_df)[0]
    crop_name = model.classes_

    top_k_element = 3

    top_k_idx = np.argsort(prediction_prob)[-top_k_element:][::-1]

    top_k_crops = [(crop_name[i], prediction_prob[i]) for i in top_k_idx]
    res = []
    for crop, p in top_k_crops:
        cropp = [k for k,v in crop_dict.items() if v == crop][0]
        res.append(cropp)
    return res

def rank_crops_by_yield(suitable_crops,user_features,hectares=2.5,crop_dict=crop_dict,ypm=ypm,k=3):
    result = []

    for crop in suitable_crops:
        input_data = pd.DataFrame([{
            "crop_id": crop_dict[crop],
            "N": user_features["N"],
            "P": user_features["P"],
            "K": user_features["K"],
            "temperature": user_features["T"],
            "humidity": user_features["h"],
            "rainfall": user_features["mm"]
        }])

        yph = ypm.predict(input_data)[0]

        total_yield = yph * float(hectares)

        result.append({
            "crop": crop,
            "expected_yield_tonnes": round(total_yield, 2)
        })
    result.sort(key=lambda x:x['expected_yield_tonnes'],reverse=True)
    return result[:k]

def takeParam(N,P,K,T,h,pH,mm,hectare):
    crops = classification_crop_model(N,P,K,T,h,pH,mm)
    ranked_crops = rank_crops_by_yield(crops,{"N":N,"P":P,"K":K,"T":T,"h":h,"pH":pH,"mm":mm},hectare)
    flash_message = ""

    for i, item in enumerate(ranked_crops, start=1):
        flash_message += (
            f"{i}. <b>{item['crop'].title()}</b> – "
            f"Expected Yield: {float(item['expected_yield_tonnes']):.2f} tonnes<br>"
        )
    return flash_message
