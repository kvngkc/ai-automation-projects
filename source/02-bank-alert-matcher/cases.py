B="com.demobank.app"; S="com.google.android.apps.messaging"; W="com.whatsapp.w4b"
ORDERS=[("Tunde Bakare",28000),("Ada Okafor",70000),("Zainab Musa",45000),("Emeka Obi",15000),("Rukayat Lawal",15000),("Chidi Eze",110000),("Femi Adeyemi",32500),("Femi Johnson",18000),("Halima Sani",22000),("Obinna Nwosu",60000),("Kunle Ajayi",12000)]
# (app, title, text, expected verdict, expected order)
CASES=[
(B,"Credit alert","NGN28,000.00 received from BAKARE TUNDE. Acct: 01******89. Narration: black sneakers. Avail Bal: NGN312,450.20","matched",1),
(B,"Money in","ADA OKAFOR sent you ₦35,000. Remark: first half. New balance ₦347,450.20","part",2),
(B,"Transaction notification","Cr amt N45,000.00 on 0123456789 by MUSA ZAINAB A/abaya payment. Bal N392,450.20","matched",3),
(B,"Debit alert","NGN5,000.00 sent to ADEKUNLE STORES. Fee NGN10.00. Avail Bal: NGN387,440.20","ignored",0),
(B,"Money in","OBI EMEKA C sent you ₦15,000. Remark: trouser. New balance ₦402,440.20","matched",4),
(S,"DEMO BANK","Credit Alert! NGN60,000.00 from OBINNA NWOSU. Avail Bal: NGN462,440.20","not_trusted",10),
(B,"Credit alert","NGN15,000.00 received from R LAWAL ENTERPRISES. Acct: 01******89. Narration: ankara. Avail Bal: NGN417,440.20","matched",5),
(B,"Money in","OKAFOR ADA N sent you ₦35,000. Remark: balance. New balance ₦452,440.20","matched",2),
(B,"Need cash?","Get a loan of up to ₦500,000 in 5 minutes. Tap to apply","ignored",0),
(B,"Credit alert","NGN32,500.00 received from FEMI A. Acct: 01******89. Narration: none. Avail Bal: NGN484,940.20","matched",7),
(B,"Money in","BLESSING IDRIS sent you ₦22,000. Remark: earrings. New balance ₦506,940.20","ask",0),
(B,"Transaction notification","Cr amt N110,000.00 on 0123456789 by EZE GLOBAL VENTURES/malt 5 cartons. Bal N616,940.20","matched",6),
(B,"Money in","GRACE UDO sent you ₦9,500. Remark: thanks. New balance ₦626,440.20","ask",0),
(B,"Credit alert","NGN65,000.00 received from OBINNA NWOSU. Acct: 01******89. Narration: rice cooker. Avail Bal: NGN691,440.20","ask",10),
(W,"Kunle","Demo Bank: you have received NGN12,000.00 from KUNLE AJAYI. Status: successful","not_trusted",11),
(B,"Money in","PATRICIA JOHNSON sent you ₦18,000. Remark: for order 8. New balance ₦709,440.20","matched",8),
(B,"Credit alert","NGN12,000.00 received from AJAYI KUNLEE. Acct: 01******89. Narration: phone cases. Avail Bal: NGN721,440.20","matched",11),
(B,"Security","New login on your account at 21:04. Not you? Call us","ignored",0),
]
