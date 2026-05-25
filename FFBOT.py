# 🔥 OGGY_BOT_FINAL.py - CHUMT KA DARINDA 😈
# FULL POWER - TARGET, APPROVE, MUTE, TAGALL, GAALI

from telethon import TelegramClient, events, errors
import asyncio
import random
import re

# === CONFIG ===
API_ID = 36884577
API_HASH = 'da0f01eaa52150056987ba768186ee66'
SESSION_NAME = 'SPAM'
OWNER_ID = 8477195695
BOT_USERNAME = "uroggy"  # JO TAG NAHI HOGA

admin_list = {8477195695}
approved_users = set()      # APPROVED USERS
target_users = set()        # TARGET USERS (NUMERICAL/USERNAME/REPLY)
muted_users = set()         # MUTED USERS
banned_users = set()        # BANNED USERS
spam_active = False
spam_task = None

client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

# ========== GAALI DATABASE ==========
RAID_TEXTS = [
    "Bᴇᴛᴀ Gᴀʟᴀᴛ Jᴀᴡᴀʙ Aʙ Tᴇʀɪ Mᴀ Kɪ Cʜᴜᴅᴀʏɪ Hᴏɢɪ 😁🙌🏻🔥",
    "ठीक है अलविदा मैं जल्द ही तुम्हारी माँ का भोसड़ा चोदने आऊँगा",
    "Cʜʟ🦁🔥 Tᴇʀɪ 🦁🔥Mᴀᴀ 🦁🔥Rɴᴅɪ 🔥🦁",
    "दूर हट मादरचौद के बच्चे 🙏🔥🙏🔥🙏🔥🙏🔥",
    "उठक बैठक लगा 𝘙𝘢𝘯𝘥𝘪𝘬𝘦 🤢🔥",
    "ओय कमजोर तेरी माँ रंडी हे रंडी 🖖🏼🖖🏼🖖🏼",
    "𝙎𝙐𝙉 𝘽𝙀𝙏𝘼 𝙄𝙉𝘿𝙄𝘼 𝙄𝙎 𝙈𝙔 𝘾𝙊𝙐𝙉𝙏𝙍𝙔 🇮🇳 𝘼𝙉𝘿 𝘼𝙇𝙇 𝙄𝙉𝘿𝙄𝘼𝙉𝙎 𝘼𝙍𝙀 𝙁𝘾𝙆𝙄𝙉𝙂 𝙔𝙊𝙐𝙍 𝙈𝙊𝙏𝙃𝙀𝙍 𝙅𝙊𝙍 𝙎𝙀 𝘼𝙃 𝘼𝙃 𝘼𝙃",
    "तेरी मां चुदेगी कमजोर 🤪🤞🏿",
    "Teri Maa रंडी 😂❤️",
    "तेरी माँ चोदकर लंगड़ी कर दूंगा 🍓👉🏿",
    "𝙇𝙐𝙉𝘿 𝘾𝙃𝙐𝙎 🥶➿",
    "🚏Stop🚦Aagey तेरी माँ चुदेगी 💝",
    "𝘽𝘼𝙐𝙉𝙀 मादरचोद 💙 ꧁🤮꧂",
    "𝐓ᴇʀ𝐈 𝐌ᴀ𝐀 𝐊ᴇ 𝐁ʜᴏsᴅ𝐄 𝐌ᴇɪ𝐍 𝐀ᴀ𝐆 😃🔥😊🔥😉🔥",
    "ᴛᴜ ᴛᴏ ᴍᴀ ᴄʜᴜᴅᴀ ʀɴᴅʏᴋᴇ 🤣🤣🤣",
    "_✍🏻 𝐘ᴇ 𝐃ᴇᴋʜ ˢᶜʳⁱᵖᵗ ˡⁱᵏʰ ʳᵃʰᵃ ʰᵘ 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐊ᴇ 𝐁ʜᴏsᴅᴇ 𝐌ᴇɪɴ 😂😂😂",
    "Teri Maa Ke भोसड़े में Theater Kholke सैयारा चला दूंगा 🔈🔈🔥🔥🔥🔥😂😂😂🔈🔈🔈",
    "ᴛᴇʀɪ ᴍᴀᴀ ᴋɪ ʙᴜʀ ᴘᴇ ʜᴀᴍʟᴀ 😬❤️😆🔥",
    "ᴄʜᴜᴅᴋᴀᴅ ʜɪ ʀʜᴇɢᴀ ᴄʏᴀ? 😡",
    "ʀɴᴅʏᴋᴇ ʟᴀᴅᴋᴇ ʙʜɢ ᴊᴀ ᴋᴀᴍᴊᴏʀ ᴍᴄ",
    "तेरी माँ कुत्तियां भाग मत हकले 🤩👐🏿",
    "𝐓ᴜ 𝐑ꫝꪀᴅ𝐈 ---×❤️×---",
    "Mar Gya Kya Mc ",
    "𝗠𝗔𝗗𝗔𝗥𝗖𝗛𝗢𝗗 𝗟𝗔𝗗𝗗 𝗔𝗕 𝗧𝗨 😭",
    "𝘨𝘢𝘺𝘢𝘣 𝘮𝘵 𝘩𝘰 😹",
    "𝘳𝘢𝘯𝘥𝘺 ji",
    "𝐓ᴇʀI 𝐌ᴀA 𝐊ᴇ 𝐒ᴀᴛH 𝐗xx 𝐊ᴀR 𝐃ᴜɴɢA 😜😜🔥🔥😜🔥",
    "Teri Maa Ke Bhosde Se Pani Nikal Raha 💦",
    "ʳᵃⁿᵈʸ ᵐᵃ ᵏᵉ bache 😫😫",
    "Teri chudai 🦋 ˢᶜʳⁱᵖᵗ ᵇʸ ᶻᵉⁿᵒ 🦋",
    "𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐂ʜᴜᴅᴋᴇ 𝐁ʜᴀᴀɢ 𝐑ᴀʜɪ -----> 🏃🏻‍♀️🔥🤸🏻‍♀️🔥🏃🏻‍♀️🔥🤸🏻‍♀️🔥",
    "🤣🔥ʀᴀɴᴅɪ🤣🔥ᴋᴇ🤣🔥ʙᴀᴄ᭄ᴇ🤣🔥",
    "sᴄʀɪᴘᴛ ᴛᴇʀᴇ ʙᴀᴀᴘ @lazyzeno ᴋɪ ʜᴀɪ 🎀",
    "Tᴜ Mᴄ Tᴇʀᴀ Bᴀᴀᴘ Mᴄ 😜🔥😂❤️",
    "𝐑ᴀɴᴅᴀʟ 𝐁ʀᴏ Kitna Chudoge ?",
    "𝐓ᴇʀ𝐈 𝐌ᴀ𝐀 𝐂ʜᴏᴅᴛ𝐄 𝐇ᴜʏ𝐄 𝐆ᴀᴍ𝐄 𝐎ᴠᴇ𝐑 😉⚡️😉⚡️",
    "सुन मादरचोद 🤢🔥💞 𝐓ᴇʀ𝐈 𝐌ᴀ𝐀 𝐑ᴀɴᴅ𝐈 🩵🩷🩶",
    "ᴄʜᴀʟ ᴄʜᴀʟ ᴄʜᴀʟ ʀɴᴅʏ 💀",
    "ᴛᴜ ᴄʜᴜᴅᴛᴀ ʀᴇʜ ʀɴᴅʏᴋᴇ [🪐]",
    "❤️😂❤️😂 ɹnq ɐʞ ɐɐɯ ᴉɹǝʇ"
]

EMOJIS = ["🎩","🪄","🩵","🧙‍♂️","🌷","❤️‍🩹","👞","🤮","🤣","😭","💔","🥺","😁","👿","🚀","🔥","🥹","😬","🙄","😎","👽","👾","😈","👹","🤡","👋🏿","🤞🏿","🙀","👌🏿","🤟🏿","🐒","🦁","🐅","🦓","🐮"]

def get_gaali(uid=None, name=None):
    gaali = random.choice(RAID_TEXTS)
    for _ in range(random.randint(1, 3)):
        gaali += f" {random.choice(EMOJIS)}"
    if uid and name:
        return f"[{name}](tg://user?id={uid}) {gaali}"
    return f"**{gaali}**"

def is_admin(uid):
    return uid in admin_list

def is_owner(uid):
    return uid == OWNER_ID

# ========== APPROVE SYSTEM ==========
@client.on(events.NewMessage(pattern=r'^\.approve$'))
async def approve_user(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN APPROVE KAR SAKTA HAI!")
    if event.is_reply:
        user = await event.get_reply_message()
        approved_users.add(user.sender_id)
        await event.reply(f"✅ APPROVED: {user.sender.first_name}\n🔓 AB TARGET SET KAR SAKTA HAI!")
    else:
        await event.reply("⚠️ REPLY KARO JISE APPROVE KARNA HAI!")

@client.on(events.NewMessage(pattern=r'^\.disapprove$'))
async def disapprove_user(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN DISAPPROVE KAR SAKTA HAI!")
    if event.is_reply:
        user = await event.get_reply_message()
        approved_users.discard(user.sender_id)
        target_users.discard(user.sender_id)
        await event.reply(f"❌ DISAPPROVED: {user.sender.first_name}\n🔒 AB TARGET SET NAHI KAR SAKTA!")
    else:
        await event.reply("⚠️ REPLY KARO JISE DISAPPROVE KARNA HAI!")

# ========== TARGET SYSTEM ==========
@client.on(events.NewMessage(pattern=r'^\.target(?:\s+(\d+))?(?:\s+@?(\w+))?$'))
async def set_target(event):
    if not is_admin(event.sender_id) and event.sender_id not in approved_users:
        return await event.reply("❌ YOU ARE NOT APPROVED! PEHLE .approve KARO!")
    
    target_id = None
    target_name = None
    
    # Case 1: Numerical ID
    if event.pattern_match.group(1):
        target_id = int(event.pattern_match.group(1))
        try:
            user = await client.get_entity(target_id)
            target_name = user.first_name
        except:
            target_name = str(target_id)
    
    # Case 2: Username
    elif event.pattern_match.group(2):
        username = event.pattern_match.group(2)
        try:
            user = await client.get_entity(username)
            target_id = user.id
            target_name = user.first_name
        except:
            return await event.reply(f"❌ USERNAME @{username} NAHI MILA!")
    
    # Case 3: Reply
    elif event.is_reply:
        user = await event.get_reply_message()
        target_id = user.sender_id
        target_name = user.sender.first_name
    
    else:
        return await event.reply("⚠️ USE: .target 123456789 YA .target @username YA REPLY KARO")
    
    if target_id == OWNER_ID:
        return await event.reply("❌ OWNER KO TARGET NAHI KAR SAKTE!")
    
    target_users.add(target_id)
    await event.reply(f"🎯 TARGET ADDED: {target_name}\n💀 AB ISKE HAR REPLY PAR GAALI MILEGI!")

@client.on(events.NewMessage(pattern=r'^\.remove$'))
async def remove_target(event):
    if not is_admin(event.sender_id) and event.sender_id not in approved_users:
        return await event.reply("❌ YOU ARE NOT APPROVED!")
    
    if event.is_reply:
        user = await event.get_reply_message()
        target_users.discard(user.sender_id)
        await event.reply(f"✅ TARGET REMOVED: {user.sender.first_name}")
    elif len(target_users) > 0:
        target_users.clear()
        await event.reply("✅ ALL TARGETS REMOVED!")
    else:
        await event.reply("⚠️ REPLY KARO YA KOI TARGET HAI HI NAHI!")

@client.on(events.NewMessage(pattern=r'^\.targets$'))
async def list_targets(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN DEKH SAKTA HAI!")
    if target_users:
        text = "🎯 **ACTIVE TARGETS**\n\n"
        for uid in target_users:
            try:
                user = await client.get_entity(uid)
                text += f"👤 {user.first_name} - `{uid}`\n"
            except:
                text += f"👤 Unknown - `{uid}`\n"
        await event.reply(text)
    else:
        await event.reply("📭 KOI TARGET NAHI HAI!")

# ========== GAALI COMMAND ==========
@client.on(events.NewMessage(pattern=r'^\.gali(?:\s+(\d+))?$'))
async def gali_command(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN USE KAR SAKTA HAI!")
    
    count = 1000
    if event.pattern_match.group(1):
        count = int(event.pattern_match.group(1))
        if count > 50000:
            count = 50000
    
    if not event.is_reply:
        return await event.reply("⚠️ KISI KI MESSAGE PE REPLY KARO AUR .gali LIKHO!")
    
    target = await event.get_reply_message()
    uid = target.sender_id
    name = target.sender.first_name or "MC"
    
    await event.reply(f"🔥 GAALI SHURU: {count} TIMES\n👤 TARGET: {name}")
    
    for i in range(count):
        try:
            await client.send_message(event.chat_id, get_gaali(uid, name))
            if i % 100 == 0:
                await asyncio.sleep(0.01)
        except:
            pass
    
    await event.reply(f"✅ {count} GAALIYAN DI! 💀")

# ========== TAGALL ==========
@client.on(events.NewMessage(pattern=r'^\.tagall$'))
async def tag_all(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN USE KAR SAKTA HAI!")
    
    if not event.is_reply:
        return await event.reply("⚠️ KISI GROUP KE MESSAGE KO REPLY KARO AUR .tagall LIKHO!")
    
    target_msg = await event.get_reply_message()
    group_id = target_msg.chat_id
    
    await event.reply("🔥 TAGALL SHURU - SABKO TAG KARUNGA (OWNER + ADMIN + USER)\n🚫 SIRF @uroggy KO NAHI TAG KARUNGA!")
    
    try:
        participants = await client.get_participants(group_id)
        tagged = 0
        
        for user in participants:
            if user.bot:
                continue
            if user.username and user.username.lower() == BOT_USERNAME.lower():
                continue
            if user.id == OWNER_ID:
                continue
            
            try:
                gaali = get_gaali(user.id, user.first_name or "User")
                await client.send_message(group_id, gaali)
                tagged += 1
                await asyncio.sleep(0.2)
            except:
                pass
        
        await event.reply(f"✅ TAGALL COMPLETE!\n👥 {tagged} USERS TAGGED + GAALI!")
    except Exception as e:
        await event.reply(f"❌ ERROR: {str(e)[:100]}\nPERMISSION CHAHIYE!")

# ========== MUTE SYSTEM ==========
@client.on(events.NewMessage(pattern=r'^\.mute$'))
async def mute_user(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN MUTE KAR SAKTA HAI!")
    
    if event.is_reply:
        user = await event.get_reply_message()
        if user.sender_id == OWNER_ID:
            return await event.reply("❌ OWNER KO MUTE NAHI KAR SAKTE!")
        muted_users.add(user.sender_id)
        await event.reply(f"🔇 MUTED: {user.sender.first_name}\n🗑️ AB ISKE SAARE MESSAGES DELETE HONGE!")
    else:
        await event.reply("⚠️ REPLY KARO JISE MUTE KARNA HAI!")

@client.on(events.NewMessage(pattern=r'^\.unmute$'))
async def unmute_user(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN UNMUTE KAR SAKTA HAI!")
    
    if event.is_reply:
        user = await event.get_reply_message()
        muted_users.discard(user.sender_id)
        await event.reply(f"🔊 UNMUTED: {user.sender.first_name}")
    else:
        await event.reply("⚠️ REPLY KARO JISE UNMUTE KARNA HAI!")

@client.on(events.NewMessage(pattern=r'^\.mutelist$'))
async def list_muted(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN DEKH SAKTA HAI!")
    if muted_users:
        text = "🔇 **MUTED USERS**\n\n"
        for uid in muted_users:
            try:
                user = await client.get_entity(uid)
                text += f"👤 {user.first_name} - `{uid}`\n"
            except:
                text += f"👤 Unknown - `{uid}`\n"
        await event.reply(text)
    else:
        await event.reply("📭 KOI MUTED USER NAHI HAI!")

# ========== MUTE ALL ==========
@client.on(events.NewMessage(pattern=r'^\.muteall$'))
async def mute_all(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN USE KAR SAKTA HAI!")
    
    try:
        participants = await client.get_participants(event.chat_id)
        muted_count = 0
        
        for user in participants:
            if not user.bot and user.id != OWNER_ID:
                muted_users.add(user.id)
                muted_count += 1
        
        await event.reply(f"🔇 MUTE ALL COMPLETE!\n👥 {muted_count} USERS MUTED!\n👑 OWNER SAFE HAI!")
    except Exception as e:
        await event.reply(f"❌ ERROR: {str(e)[:100]}")

# ========== UNMUTE ALL ==========
@client.on(events.NewMessage(pattern=r'^\.unmuteall$'))
async def unmute_all(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN USE KAR SAKTA HAI!")
    
    muted_users.clear()
    await event.reply("🔊 UNMUTE ALL COMPLETE!\n✅ SABKE MUTE HAT GAYE!")

# ========== BAN SYSTEM ==========
@client.on(events.NewMessage(pattern=r'^\.ban$'))
async def ban_user(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN BAN KAR SAKTA HAI!")
    
    if event.is_reply:
        user = await event.get_reply_message()
        if user.sender_id == OWNER_ID:
            return await event.reply("❌ OWNER KO BAN NAHI KAR SAKTE!")
        banned_users.add(user.sender_id)
        await event.reply(f"🚫 BANNED: {user.sender.first_name}\n💀 AB ISKA KUCH NAHI CHALEGA!")
    else:
        await event.reply("⚠️ REPLY KARO JISE BAN KARNA HAI!")

@client.on(events.NewMessage(pattern=r'^\.unban$'))
async def unban_user(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN UNBAN KAR SAKTA HAI!")
    
    if event.is_reply:
        user = await event.get_reply_message()
        banned_users.discard(user.sender_id)
        await event.reply(f"✅ UNBANNED: {user.sender.first_name}")
    else:
        await event.reply("⚠️ REPLY KARO JISE UNBAN KARNA HAI!")

@client.on(events.NewMessage(pattern=r'^\.banall$'))
async def ban_all(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN USE KAR SAKTA HAI!")
    
    try:
        participants = await client.get_participants(event.chat_id)
        banned_count = 0
        
        for user in participants:
            if not user.bot and user.id != OWNER_ID:
                banned_users.add(user.id)
                banned_count += 1
        
        await event.reply(f"🚫 BAN ALL COMPLETE!\n👥 {banned_count} USERS BANNED!\n👑 OWNER SAFE HAI!")
    except Exception as e:
        await event.reply(f"❌ ERROR: {str(e)[:100]}")

@client.on(events.NewMessage(pattern=r'^\.banlist$'))
async def list_banned(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN DEKH SAKTA HAI!")
    if banned_users:
        text = "🚫 **BANNED USERS**\n\n"
        for uid in banned_users:
            try:
                user = await client.get_entity(uid)
                text += f"👤 {user.first_name} - `{uid}`\n"
            except:
                text += f"👤 Unknown - `{uid}`\n"
        await event.reply(text)
    else:
        await event.reply("📭 KOI BANNED USER NAHI HAI!")

# ========== AUTO DELETE MUTED MESSAGES ==========
@client.on(events.NewMessage)
async def delete_muted_messages(event):
    if event.sender_id == OWNER_ID:
        return
    if event.sender_id in muted_users and not event.out:
        try:
            await event.delete()
        except:
            pass

# ========== AUTO ABUSE FOR TARGETS ==========
@client.on(events.NewMessage)
async def auto_abuse_target(event):
    if event.sender_id in target_users and not event.out:
        await asyncio.sleep(0.1)
        uid = event.sender_id
        name = event.sender.first_name or "MC"
        await event.reply(get_gaali(uid, name))

# ========== BANNED USERS CAN'T DO ANYTHING ==========
@client.on(events.NewMessage)
async def block_banned(event):
    if event.sender_id in banned_users and event.sender_id != OWNER_ID:
        try:
            await event.delete()
        except:
            pass

# ========== GLOBAL SPAM ==========
async def spam_all_groups():
    global spam_active
    while spam_active:
        try:
            dialogs = await client.get_dialogs()
            for dialog in dialogs:
                if dialog.is_group and spam_active:
                    try:
                        await client.send_message(dialog.id, get_gaali())
                        await asyncio.sleep(0.5)
                    except:
                        pass
            await asyncio.sleep(2)
        except:
            await asyncio.sleep(2)

@client.on(events.NewMessage(pattern=r'^\.tdrall$'))
async def start_tdrall(event):
    global spam_active, spam_task
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN USE KAR SAKTA HAI!")
    
    if spam_active:
        return await event.reply("⚠️ PEHLE SE ACTIVE HAI! .stopall USE KARO!")
    
    spam_active = True
    spam_task = asyncio.create_task(spam_all_groups())
    await event.reply("🔥 TDRALL ACTIVATED!\n💀 SAB GROUPS MEIN GAALI JAayegi!\n🛑 STOP: .stopall")

@client.on(events.NewMessage(pattern=r'^\.tdrallstop$'))
async def stop_tdrall(event):
    global spam_active, spam_task
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN ROK SAKTA HAI!")
    
    if spam_active:
        spam_active = False
        if spam_task:
            spam_task.cancel()
        await event.reply("🛑 TDRALL STOPPED!")
    else:
        await event.reply("⚠️ TDRALL ACTIVE NAHI HAI!")

# ========== STOP ALL ==========
@client.on(events.NewMessage(pattern=r'^\.stopall$'))
async def stop_all(event):
    global spam_active, spam_task
    
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN STOPALL USE KAR SAKTA HAI!")
    
    spam_active = False
    if spam_task:
        spam_task.cancel()
    
    await event.reply("🛑 **SAB KUCH BAND HO GAYA!**\n\n✅ TDRALL STOPPED\n✅ ALL SPAMS STOPPED\n\n💀 CHILL KAR!")

# ========== STATUS ==========
@client.on(events.NewMessage(pattern=r'^\.status$'))
async def show_status(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN DEKH SAKTA HAI!")
    
    await event.reply(f"""
📊 **OGGY BOT STATUS**

━━━━━━━━━━━━━━━━━━━
🎯 **TARGETS:** {len(target_users)}
👥 **APPROVED:** {len(approved_users)}
🔇 **MUTED:** {len(muted_users)}
🚫 **BANNED:** {len(banned_users)}
💀 **TDRALL:** {'🟢 ACTIVE' if spam_active else '🔴 INACTIVE'}
━━━━━━━━━━━━━━━━━━━

👑 **OWNER:** OGGY
🔥 **STATUS:** FULL POWER
💀 .stopall - SAB BAND
━━━━━━━━━━━━━━━━━━━
""")

# ========== HELP ==========
@client.on(events.NewMessage(pattern=r'^\.help$'))
async def show_help(event):
    if not is_admin(event.sender_id):
        return await event.reply("❌ SIRF ADMIN HELP DEKH SAKTA HAI!")
    
    await event.reply("""
🔥 **OGGY BOT - CHUMT KA DARINDA** 🔥

━━━━━━━━━━━━━━━━━━━
✅ **APPROVE SYSTEM**
.approve (reply) - APPROVE USER
.disapprove (reply) - REMOVE APPROVAL

🎯 **TARGET SYSTEM**
.target @user/ID/reply - ADD TARGET
.remove (reply) - REMOVE TARGET
.targets - SHOW TARGETS

💀 **ABUSE COMMANDS**
.gali 10000 (reply) - GAALI SPAM
.tagall (reply) - TAG ALL + GAALI

🔇 **MUTE SYSTEM**
.mute (reply) - MUTE USER
.unmute (reply) - UNMUTE
.muteall - MUTE EVERYONE
.unmuteall - UNMUTE EVERYONE
.mutelist - SHOW MUTED

🚫 **BAN SYSTEM**
.ban (reply) - BAN USER
.unban (reply) - UNBAN
.banall - BAN EVERYONE
.banlist - SHOW BANNED

💀 **SPAM COMMANDS**
.tdrall - ALL GROUPS SPAM
.tdrallstop - STOP SPAM
.stopall - STOP EVERYTHING

📊 **OTHER**
.status - SHOW STATUS
.help - THIS MENU

━━━━━━━━━━━━━━━━━━━
👑 OWNER: OGGY
🔥 NO RULES - NO LIMITS
💀 CHUMT KA DARINDA
━━━━━━━━━━━━━━━━━━━
""")

# ========== RUN ==========
async def main():
    print("🔥 OGGY BOT FINAL - CHUMT KA DARINDA")
    print("💀 FULL POWER MODE - NO RULES")
    print("=" * 40)
    print(f"👑 OWNER ID: {OWNER_ID}")
    print(f"👥 ADMINS: {admin_list}")
    print("=" * 40)
    print("\n✅ BOT IS LIVE!")
    print("📌 .help FOR ALL COMMANDS")
    print("💀 .stopall TO STOP EVERYTHING")
    print("")
    
    await client.run_until_disconnected()

with client:
    client.loop.run_until_complete(main())