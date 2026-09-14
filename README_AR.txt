مشروع: EM Wave Tools (حساب الموجات الكهرومغناطيسية عند السقوط العمودي)

الغرض:
أدوات برمجية خفيفة واحترافية لحساب موجات المستوى الكهرومغناطيسية عند السقوط العمودي بين وسطين متجانسين (خاسر أو غير خاسر)، مع أدوات رسم، وأمثلة، واختبارات وحدات. كل الثوابت بوحدات SI، ولا يوجد أي كود واجهات رسومية.

التثبيت السريع:
1) يفضّل إنشاء بيئة افتراضية
2) تنفيذ: pip install -r em_wave_tools/requirements.txt

تشغيل الأمثلة:
- مثال الدوال المباشرة: python -m em_wave_tools.examples.demo_air_to_copper
- مثال الواجهات الكائنية (OO): python -m em_wave_tools.examples.oo_demo

تشغيل الاختبارات:
- باستخدام pytest: pytest -q

هيكل المشروع (ماذا يفعل كل ملف/مجلد؟):

em_wave_tools/
  __init__.py
    - يعرّف واجهة التصدير للمكتبة (ثوابت، دوال أساسية، دوال قدرة، الرسم، والنماذج OO).

  constants.py
    - تعريف الثوابت الفيزيائية الأساسية بوحدات SI:
      eps0 (F/m)، mu0 (H/m)، c0 (m/s)، eta0 (Ohm).

  utils.py
    - توابع مساعدة عامة:
      is_finite_number: فحص الرقم.
      validate_positive/validate_non_negative: تحقق من المدخلات.
      omega(freq): يحسب التردد الزاوي ω = 2πf.

  materials.py
    - نمذجة وسيطة (Material) على مستوى الدوال:
      complex_permittivity(eps_r, sigma, freq): يعيد ε_c المركّبة: ε_c = ε0(ε_r - j σ/(ωε0)).
      intrinsic_impedance(mu_r, eps_r, sigma, freq): يعيد الممانعة المميزة η = sqrt(μ0 μ_r / ε_c).
    - يتحقق من صحة المدخلات ويرمي استثناءات واضحة.

  propagation.py
    - حساب ثوابت الانتشار للوسط:
      propagation_constants(mu_r, eps_r, sigma, freq) -> (alpha, beta)
      باستخدام صيغ ثابتة رقمياً:
        x = σ/(ωε)
        α = ω sqrt( (μ ε / 2) ( sqrt(1 + x^2) - 1 ) )
        β = ω sqrt( (μ ε / 2) ( sqrt(1 + x^2) + 1 ) )
      skin_depth(alpha): δ = 1/α

  coefficients.py
    - معاملات فرينل عند السقوط العمودي (مجالياً):
      reflection_coefficient(eta1, eta2): r = (η2 − η1)/(η2 + η1)
      transmission_coefficient_field(eta1, eta2): t = 2η2/(η1 + η2)

  power.py
    - كميات القدرة من المعاملات الحقلية:
      power_reflectance(r): |R|² = |r|²
      power_transmittance(t, eta1, eta2): |T|² = (Re{η2}/Re{η1}) |t|²
      transmission_through_thickness(t, eta1, eta2, alpha, d):
        T_after = |T|² * exp(-2 α d)
    - جديد: transmission_through_layer(medium1, medium2, freq, thickness)
      يُعيد قاموساً يحتوي على:
        r_field, t_field, R_power, T_power_no_loss, T_power_after, alpha, beta, skin_depth
      حيث يتم احتساب التوهين خلال السماكة: T_after = T * exp(-2 α thickness).

  plots.py
    - أدوات الرسم باستخدام matplotlib (بدون GUI، يحفظ PNG):
      plot_wave(E0, freq, eta1, eta2, alpha, beta, t_field, ...):
        يرسم الموجة الساقطة + المنعكسة لـ z<0 والمنقولة (مع التوهين) لـ z>0.
      جديد: plot_interface_wave(medium1, medium2, freq, E0, ...):
        يعتمد على طبقة النماذج (Medium, Interface) لحساب المعاملات ورسمها قبل وبعد السطح.

  models/
    __init__.py
      - يصدّر الصفّين Medium و Interface.

    medium.py
      - صف Medium (نموذج وسط متجانس):
        الحقول: eps_r, mu_r, sigma, name
        الدوال:
          complex_permittivity(freq) -> ε_c
          intrinsic_impedance(freq) -> η
          propagation_constants(freq) -> (α, β)
        داخلياً يستخدم دوال modules: materials.py, propagation.py

    interface.py
      - صف Interface (سطح فاصِل بين وسطين):
        الحقول: medium1, medium2, name
        الدوال:
          reflection_coefficient(freq) -> r
          transmission_coefficient(freq) -> t
          power_reflectance(freq) -> |R|²
          power_transmittance(freq) -> |T|²
        داخلياً يستخدم: coefficients.py, power.py

  examples/
    demo_air_to_copper.py
      - مثال عملي باستخدام الدوال مباشرةً: يحسب η1, η2, α, β, r, t, |R|², |T|², δ
        ويرسم الشكل wave_air_to_copper.png.

    oo_demo.py
      - مثال واجهات كائنية: ينشئ Medium للهواء والنحاس و Interface بينهما
        يحسب نفس القيم + يستدعي transmission_through_layer(s)
        ويرسم oo_interface_wave.png عبر plot_interface_wave.

  tests/
    test_basic.py
      - اختبارات أساسية:
        * ε_c عند 1 GHz ولوسط عديم الفقد (σ=0) → الجزء التخيلي≈0
        * r لوسطين متماثلين≈0
        * حفظ القدرة في وسطين عديمي الفقد: |R|² + |T|² ≈ 1
        * δ>0 عند α>0

    test_models.py
      - اختبارات طبقة النماذج:
        * Medium.complex_permittivity لوسط عديم الفقد→ imag≈0
        * Medium.propagation_constants → α≥0 و β>0
        * Interface.reflection_coefficient لوسطين متماثلين→ ≈0
        * transmission_through_layer: تناقص T_after مع زيادة السماكة

  README.md
    - وثيقة إنجليزية تحتوي على الأغراض والمعادلات وطريقة الاستخدام.

  README_AR.txt (هذا الملف)
    - شرح عربي مفصل للمشروع وكل ملف.

  requirements.txt
    - الاعتمادات: numpy, matplotlib


المعادلات الأساسية (ملخّص):
- ε_c = ε0 ( ε_r − j σ/(ω ε0) )
- η = sqrt( μ0 μ_r / ε_c )
- x = σ/(ω ε) ;  α = ω sqrt( (μ ε / 2)( sqrt(1+x² ) − 1 ) ) ;  β = ω sqrt( (μ ε / 2)( sqrt(1+x² ) + 1 ) )
- r = (η2 − η1)/(η2 + η1) ; t = 2η2/(η1 + η2)
- |R|² = |r|² ; |T|² = (Re{η2}/Re{η1}) |t|²
- مع السماكة d: T_after = |T|² exp(-2 α d)


طريقة استخدام سريعة:
1) دوال مباشرة:
   - احسب η و (α, β) باستخدام materials.py و propagation.py
   - احسب r, t باستخدام coefficients.py
   - احسب |R|², |T|² و T_after باستخدام power.py
   - ارسم الموجة باستخدام plots.py

2) واجهات كائنية (أنظف لواجهات مستقبلية/GUI):
   - Medium(...).intrinsic_impedance(freq), .propagation_constants(freq)
   - Interface(m1, m2).reflection_coefficient(freq), .power_transmittance(freq)
   - transmission_through_layer(m1, m2, freq, thickness) لإدخال تأثير السماكة
   - plot_interface_wave(m1, m2, freq, E0, ...) لحفظ الشكل PNG

ملاحظات تصميم:
- جميع الدوال "نقية" وبدون حالة عامة (no global state).
- لا توجد تبعيات دائرية بين الوحدات.
- كل الثوابت بوحدات SI.
- لا يوجد أي GUI؛ كل الرسومات تُحفظ كصور PNG (خلفية Agg).

نصائح عملية:
- عند العمل في وسائط جيدة التوصيل (مثل النحاس)، سيكون α كبيراً و δ صغيرة جداً.
- عند وسائط عديمة الفقد (σ=0) يصبح الجزء التخيلي من ε_c صفراً ويُحفظ مجموع القدرة تقريباً (R+T≈1).


