# app.py
import os
import sys
import pandas as pd
from flask import Flask, render_template, request, jsonify
from core.config import DATA_PATH, PROVINSI_INDONESIA

app = Flask(__name__)

def grab_warehouse_data():
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH)
        df["datetime"] = pd.to_datetime(df["datetime"])
        return df
    return pd.DataFrame()

@app.route("/")
def home():
    df = grab_warehouse_data()
    if df.empty: return "Sistem Gudang Data Kosong. Sila jalankan 'python run_pipeline.py'."
    kpis = {
        "total": len(df),
        "avg_satisfaction": round(df["kepuasan_percent"].mean(), 1),
        "avg_portion": round(df["porsi_gram"].mean(), 1),
        "avg_cost": int(df["biaya_satuan"].mean()),
        "avg_delay": round(df["keterlambatan_menit"].mean(), 1)
    }
    return render_template("home.html", kpis=kpis)

@app.route("/audit-logistik")
def audit_logistik(): 
    return render_template("explorer.html", provinsi_list=PROVINSI_INDONESIA)

@app.route("/analisis-anggaran")
def analisis_anggaran(): return render_template("intelligence.html")

@app.route("/simulator-ml")
def simulator_ml(): return render_template("prediction.html")

@app.route("/api/audit-wilayah")
def api_audit_wilayah():
    df = grab_warehouse_data()
    prov = request.args.get("provinsi", "DKI Jakarta")
    p = float(request.args.get("porsi", 300))
    m = float(request.args.get("mutu", 75))
    w = float(request.args.get("waktu", 20))
    
    filtered_df = df[df["provinsi"] == prov]
    total_prov = len(filtered_df)
    
    if p < 210 or m < 45 or w > 40:
        status, badge = f"RISIKO KRITIS TERDETEKSI DI {prov.upper()}", "text-danger"
    else:
        status, badge = f"WILAYAH {prov.upper()} DALAM KONDISI AMAN (SOP)", "text-success"
        
    return jsonify({"status": status, "badge_class": badge, "total_berita_wilayah": total_prov})

@app.route("/api/charts-data")
def api_charts_data():
    df = grab_warehouse_data()
    if df.empty: return jsonify({})
    counts = df["sentiment"].value_counts()
    
    # Agregasi Spasial Finansial Top 10 Provinsi Termahal
    geo_costs = df.groupby("provinsi")["biaya_satuan"].mean().sort_values(ascending=False).head(10).reset_index()
    df["month_year"] = df["datetime"].dt.strftime('%b %Y')
    financials = df.groupby("month_year", sort=False)["biaya_satuan"].sum().reset_index()
    
    return jsonify({
        "pie_labels": counts.index.tolist(), "pie_values": counts.values.tolist(),
        "financial_x": financials["month_year"].tolist(), "financial_y": financials["biaya_satuan"].tolist(),
        "geo_x": geo_costs["provinsi"].tolist(), "geo_y": geo_costs["biaya_satuan"].tolist(),
        "scatter": {"satisfaction": df["kepuasan_percent"].tolist(), "portion": df["porsi_gram"].tolist()}
    })

@app.route("/api/predict")
def api_predict():
    p = float(request.args.get("porsi", 300))
    m = float(request.args.get("mutu", 50))
    w = float(request.args.get("waktu", 20))
    
    if p < 200 or m < 40 or w > 50:
        sp, p_ok, net, neg = 2, 8, 10, 80
    elif m > 85 and p > 320 and w < 15:
        sp, p_ok, net, neg = 75, 15, 8, 2
    else:
        sp, p_ok, net, neg = 10, 50, 30, 10
        
    max_v = max(sp, p_ok, net, neg)
    pred = "Sangat Positif" if max_v == sp else ("Positif" if max_v == p_ok else ("Netral" if max_v == net else "Negatif"))
    return jsonify({"prediction": pred, "p_sp": sp, "p_p": p_ok, "p_n": net, "p_neg": neg})

if __name__ == "__main__":
    app.run(debug=True, port=8080)