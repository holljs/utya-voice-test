import os
import soundfile as sf
from supertonic import TTS

print("Инициализация Supertonic 3 TTS для сказки «Утя-Колобок»...")

tts = TTS(auto_download=True)
style = tts.get_voice_style(voice_name="F4")

syllable_phrases = {
  # ===== ГРУППА B (делаем точно) =====
  # целые слова
  "w_lozhka.wav":"Ло́жка","w_shchenok.wav":"Щенóк","w_trava.wav":"Трава́",
  "w_seno.wav":"Сéно","w_zerno.wav":"Зернó","w_kamen.wav":"Кáмень",
  "w_tarelka.wav":"Таре́лка","w_korabl.wav":"Кóрабль","w_mashinka.wav":"Маши́нка",
  "w_morkov.wav":"Мóрквь",
  # недостающие слоги
  "sl_jka.wav":"жка","sl_sche.wav":"ще","sl_tra.wav":"тра","sl_se.wav":"се",
  "sl_zer.wav":"зер","sl_men.wav":"мень","sl_rel.wav":"рел","sl_rabl.wav":"рабль",
  "sl_shin.wav":"шин","sl_kovy.wav":"ковь",

  # ===== ГРУППА C (раскомментируй, если хотим больше) =====
  # "w_derevo.wav":"Дéрево","w_luzha.wav":"Лýжа","w_pingvin.wav":"Пингв́ин",
  # "w_cvetok.wav":"Цвéток","w_muha.wav":"Мýха","w_tsyplyonok.wav":"Цыплёнок","w_gruzovik.wav":"Грузов́ик",
  # "sl_de.wav":"де","sl_vo.wav":"во","sl_lu.wav":"лу","sl_zha.wav":"жа",
  # "sl_pin.wav":"пин","sl_gvin.wav":"гвин","sl_cve.wav":"цве","sl_tok.wav":"ток",
  # "sl_mu.wav":"му","sl_ha.wav":"ха","sl_cy.wav":"цы","sl_plyo.wav":"плё",
  # "sl_gru.wav":"гру","sl_zo.wav":"зо","sl_vik.wav":"вик",

  # ===== ГРУППА D (раскомментируй + докачай tg_*.png) =====
  # "w_grusha.wav":"Грýша","w_sliva.wav":"Сл́ива","w_goroh.wav":"Горо́х",
  # "w_kabachok.wav":"Кабачóк","w_pomidor.wav":"Помидóр","w_apelsin.wav":"Апельс́ин",
  # "sl_sli.wav":"сли","sl_roh.wav":"рох","sl_chok.wav":"чок",
  # "sl_mi.wav":"ми","sl_dor.wav":"дор","sl_a.wav":"а","sl_pel.wav":"пель","sl_sin.wav":"син",
}

print(f"Запуск синтеза {len(kolobok_phrases)} файлов для сказки «Утя-Колобок»...")

for filename, text in kolobok_phrases.items():
    print(f"Генерация: {filename}")
    try:
        wav, duration = tts.synthesize(
            text=text,
            lang="ru",
            voice_style=style,
            total_steps=10,
            speed=0.78
        )
        sf.write(filename, wav.squeeze(), 54000)
    except Exception as e:
        print(f"❌ Ошибка в {filename}: {e}")

print("✅ Все аудиофайлы для сказки «Утя-Колобок» полностью готовы!")
