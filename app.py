import streamlit as st

st.set_page_config(page_title="حاسبة علم الأرقام", page_icon="🔢")

st.title("🔢 حاسبة علم الأرقام")
st.write("أدخل اسمك الكامل باللغة الإنجليزية لاكتشاف أرقامك ودلالاتها.")

pythagorean = {
    'A': 1, 'J': 1, 'S': 1, 'B': 2, 'K': 2, 'T': 2, 'C': 3, 'L': 3, 'U': 3,
    'D': 4, 'M': 4, 'V': 4, 'E': 5, 'N': 5, 'W': 5, 'F': 6, 'O': 6, 'X': 6,
    'G': 7, 'P': 7, 'Y': 7, 'H': 8, 'Q': 8, 'Z': 8, 'I': 9, 'R': 9
}
vowels = {'A', 'E', 'I', 'O', 'U'}

meanings = {
    1: "القيادة، الاستقلالية، والمبادرة.",
    2: "التعاون، الدبلوماسية، والحساسية.",
    3: "الإبداع، التواصل، والتفاؤل.",
    4: "النظام، العمل الجاد، والاستقرار.",
    5: "الحرية، المغامرة، والتغيير.",
    6: "المسؤولية، الرعاية، والانسجام.",
    7: "التحليل العميق، الحكمة، والبحث عن المعرفة.",
    8: "الطموح، القوة، والنجاح المادي.",
    9: "الإنسانية، العطاء، والشمولية.",
    11: "رقم ماستر: الإلهام والحدس العالي.",
    22: "رقم ماستر: البناء الكبير وتحويل الأحلام لواقع.",
    33: "رقم ماستر: التعليم والخدمة الإنسانية."
}

def reduce_num(n):
    while n > 9 and n not in (11, 22, 33):
        n = sum(int(d) for d in str(n))
    return n

raw_name = st.text_input("الاسم الكامل (بالإنجليزية):", placeholder="مثال: Hamza Zarrouqy")

if st.button("احسب الأرقام"):
    clean_name = "".join(c for c in raw_name.upper() if c in pythagorean)
    if clean_name:
        total_res = reduce_num(sum(pythagorean[c] for c in clean_name))
        vowel_res = reduce_num(sum(pythagorean[c] for c in clean_name if c in vowels))
        cons_res = reduce_num(sum(pythagorean[c] for c in clean_name if c not in vowels))

        col1, col2, col3 = st.columns(3)
        col1.metric("رقم التعبير", total_res)
        col2.metric("الدافع الروحي", vowel_res)
        col3.metric("الشخصية", cons_res)

        st.subheader("دلالات أرقامك:")
        st.info(f"**رقم التعبير ({total_res}):** {meanings.get(total_res, '')}")
        st.success(f"**الدافع الروحي ({vowel_res}):** {meanings.get(vowel_res, '')}")
        st.warning(f"**رقم الشخصية ({cons_res}):** {meanings.get(cons_res, '')}")
    else:
        st.error("الرجاء إدخال اسم بحروف إنجليزية صحيحة.")
