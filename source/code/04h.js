// Made-up handbook. Swap this step for Google Docs, Notion or a folder of files.
const handbook = [
  ['Working hours', 'The shop opens at 9:00 am and closes at 6:00 pm, Monday to Saturday. Staff arrive by 8:40 am. The shop is closed on Sundays and public holidays.'],
  ['Leave', 'Each full-time staff member has 15 days of paid leave a year. Ask at least 14 days before the first day of leave. Leave is approved by the shop manager in writing.'],
  ['Sickness', 'If you are sick, call the shop manager before 8:00 am on the same day. Bring a doctor\'s note if you are away for more than 2 days.'],
  ['Refunds', 'A customer can return an unused item within 7 days with the receipt. The cashier can approve refunds up to ₦20,000. The shop manager must approve anything above that.'],
  ['Cash', 'Count the till at opening and at closing, with two people present. A difference above ₦1,000 is reported to the shop manager the same day.'],
  ['Deliveries', 'Lagos Island orders placed before 1:00 pm go out the same day. Mainland orders go out the next working day. The rider must collect a signature or a photo at the door.'],
  ['Customer data', 'Never send a customer\'s phone number or address to anyone outside the shop. Customer lists stay in the shop\'s own account and may not be copied to a personal phone.'],
  ['Pay', 'Salaries are paid on the 27th of each month. If the 27th is a weekend or a public holiday, salaries are paid on the working day before it.'],
];
return handbook.map(([section, text]) => ({ json: { section, text } }));
