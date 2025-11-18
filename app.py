
import json
from flask import Flask, render_template, request, abort, session

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_session'  # Oturum yönetimi için gizli anahtar

def load_data():
    """data.json dosyasını okur ve içeriğini döndürür."""
    try:
        with open('data.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError) as e:
        print(f"Veri dosyası okunurken hata oluştu: {e}")
        return {}

@app.route('/')
def index():
    """
    Ana sayfayı render eder ve `data.json`'dan okunan şehirlerin
    listesini şablona gönderir.
    """
    sehirler = load_data()
    return render_template('index.html', sehirler=sehirler)

@app.route('/sehir/<string:sehir_adi>')
def sehir(sehir_adi):
    """
    URL'den alınan şehir adına göre ilgili şehir sayfasını render eder.
    Veriyi data.json'dan çeker.
    """
    data = load_data()
    sehir_data = data.get(sehir_adi.lower())
    
    if not sehir_data:
        abort(404)  # Şehir bulunamazsa 404 hatası döndür
        
    return render_template('sehir.html', sehir_data=sehir_data, sehir_adi=sehir_adi)

@app.route('/puanla/<string:sehir_adi>', methods=['POST'])
def puanla(sehir_adi):
    """
    Quiz formundan gelen cevapları kontrol eder, puanı hesaplar ve sonucu
    `sonuc.html` şablonu ile gösterir.
    """
    data = load_data()
    sehir_data = data.get(sehir_adi.lower())

    if not sehir_data:
        abort(404)

    dogru_cevap_sayisi = 0
    sorular = sehir_data.get('sorular', [])
    
    for i, soru in enumerate(sorular):
        kullanici_cevabi = request.form.get(f'soru{i+1}')
        dogru_cevap = soru.get('cevap')
        if kullanici_cevabi and kullanici_cevabi.lower() == dogru_cevap.lower():
            dogru_cevap_sayisi += 1
            
    toplam_soru = len(sorular)
    puan = int((dogru_cevap_sayisi / toplam_soru) * 100 if toplam_soru > 0 else 0)

    # Puanı oturumda sakla
    if 'toplam_puan' not in session:
        session['toplam_puan'] = 0
    session['toplam_puan'] += puan
    
    return render_template(
        'sonuc.html',
        sehir_isim=sehir_data.get('isim', ''),
        toplam_soru=toplam_soru,
        dogru_cevap_sayisi=dogru_cevap_sayisi,
        puan=puan,
        toplam_puan=session['toplam_puan']
    )

@app.errorhandler(404)
def sayfa_bulunamadi(e):
    """404 hata sayfasını render eder."""
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True, port=5001)
