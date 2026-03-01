// supabase-config.js
const SUPABASE_URL = 'https://chxatjglfclijljjcfso.supabase.co';
const SUPABASE_ANON_KEY = 'sb_publishable_SSk3PzqcWuB_R51Z8ZgwDw_VRW-fif9';

// 'window.' eklemek, değişkeni global yapar ve her yerden erişmeni sağlar
window.supabaseClient = supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);