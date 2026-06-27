function jalankanSimulasiNasional() {
    const prov = document.getElementById('audit-provinsi')?.value || "DKI Jakarta";
    const p = document.getElementById('audit-p')?.value || 300;
    const m = document.getElementById('audit-m')?.value || 75;
    const w = document.getElementById('audit-w')?.value || 20;
    
    if (!document.getElementById('lbl-p')) return;
    document.getElementById('lbl-p').innerText = p + " gr";
    document.getElementById('lbl-m').innerText = m + "%";
    document.getElementById('lbl-w').innerText = w + " mnt";

    fetch(`/api/audit-wilayah?provinsi=${prov}&porsi=${p}&mutu=${m}&waktu=${w}`)
    .then(res => res.json())
    .then(data => {
        const out = document.getElementById('audit-status-output');
        out.innerText = data.status;
        out.className = "fw-bold my-4 " + data.badge_class;
        document.getElementById('lbl-total-prov').innerText = data.total_berita_wilayah;
    });
}

function jalankanPrediksiNasional() {
    const p = document.getElementById('sim-p')?.value || 300;
    const m = document.getElementById('sim-m')?.value || 50;
    const w = document.getElementById('sim-w')?.value || 20;
    
    // TAMBAHKAN BARIS INI: Mengubah teks angka di atas slider secara real-time
    if (document.getElementById('lbl-sim-p')) {
        document.getElementById('lbl-sim-p').innerText = p + " gr";
        document.getElementById('lbl-sim-m').innerText = m + "%";
        document.getElementById('lbl-sim-w').innerText = w + " mnt";
    }
    
    if (!document.getElementById('pred-output-kelas')) return;

    fetch(`/api/predict?porsi=${p}&mutu=${m}&waktu=${w}`)
    .then(res => res.json())
    .then(data => {
        const out = document.getElementById('pred-output-kelas');
        out.innerText = data.prediction.toUpperCase();
        
        if(data.prediction.includes("Sangat")) out.className = "fw-bold my-2 text-success";
        else if(data.prediction.includes("Positif")) out.className = "fw-bold my-2 text-info";
        else if(data.prediction.includes("Netral")) out.className = "fw-bold my-2 text-warning";
        else out.className = "fw-bold my-2 text-danger";

        document.getElementById('b-sp').style.width = data.p_sp + "%";
        document.getElementById('b-p').style.width = data.p_p + "%";
        document.getElementById('b-n').style.width = data.p_n + "%";
        document.getElementById('b-neg').style.width = data.p_neg + "%";
    });
}

document.addEventListener("DOMContentLoaded", function() {
    if (document.getElementById('audit-provinsi')) jalankanSimulasiNasional();
    if (document.getElementById('sim-p')) jalankanPrediksiNasional();

    fetch('/api/charts-data').then(res => res.json()).then(data => {
        const theme = { 
            paper_bgcolor: 'rgba(0,0,0,0)', 
            plot_bgcolor: 'rgba(0,0,0,0)', 
            font: { color: '#1e293b', family: 'Inter' }, // Berubah dari #94a3b8 ke #1e293b
            margin: { t: 40, r: 20, l: 40, b: 40 } 
        };
        
        if (document.getElementById('chart-pie')) {
            Plotly.newPlot('chart-pie', [{ labels: data.pie_labels, values: data.pie_values, type: 'pie', hole: 0.4, marker: { colors: ['#10b981', '#38bdf8', '#f59e0b', '#ef4444'] } }], { ...theme, title: 'Proporsi Matriks Sentimen 4-Kelas Nasional' });
            Plotly.newPlot('chart-hist', [{ x: data.scatter.satisfaction, type: 'histogram', marker: { color: '#6366f1', opacity: 0.75 } }], { ...theme, title: 'Kerapatan Sebaran Indeks Gizi (%)' });
        }
        if (document.getElementById('chart-geo-bar')) {
            Plotly.newPlot('chart-geo-bar', [{ x: data.geo_x, y: data.geo_y, type: 'bar', marker: { color: '#f43f5e' } }], { ...theme, title: 'Top 10 Provinsi dengan Rataan Anggaran Kontrak Satuan Tertinggi (Rp)' });
            Plotly.newPlot('chart-bar-trends', [{ x: data.financial_x, y: data.financial_y, type: 'scatter', mode: 'lines+markers', line: { color: '#38bdf8' } }], { ...theme, title: 'Tren Kecepatan Pembakaran Anggaran Finansial Bulanan Nasional' });
        }
    });
});