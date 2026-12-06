(*1*)
(* id: 7c1e5a2b-3f4d-4e8a-9b61-2d0c8f5e9a17 · ff_gaeilgekernel · cell 1 of 1 · updated 2026-12-06 22:11 UTC *)
(* GaeilgeKernel: the CCN Cloud kernel of Gaeilge · Léigh agus Scríobh (GitHub ccn-gaelic), the Seanchaí's voice.
   © 2026 Computational Classnotes · CC BY-NC-SA 4.0
   By Dara O Shayda and Hikari Noor Hoshino (星野ヌール), AI System Programming Laboratory

   What it does
     mode "ping"  needs no key; says which deployment is live, whether both key objects can be read
                  (true or false only), and whether chat is open to readers.
     mode "chat"  passes the reader's conversation (messages only) to the chat service with the key read from
                  chatKeyObject, under the Seanchaí's own instructions (persona, below): the page cannot change them,
                  the model or the limits. Reply as text_b64. The key is never returned.
                  openChat = True: open to every reader without a key, as Han Kitab's Ask (HanKitabKernel v002),
                  capped at maxTokens, maxMessages and maxChars. openChat = False: the CCN Key is needed.
     Text goes both ways as base64 of UTF-8.

   Deploying (the owner; nothing here writes to the Cloud until you evaluate it). A public page calls it, so it
   lives in the ccn account (common/cloud-accounts.md): sign in to ccn (mode = ccn), then
     1. Once, in a new notebook closed without saving:
          CloudPut["<the pass key, at least 20 characters>", "Gaeilge/passkey", Permissions -> "Private"]
          CloudPut["<the chat key from Anthropic>", "Gaeilge/apikey", Permissions -> "Private"]
     2. Open this notebook fresh, evaluate its one cell, quit. It deploys only in ccn (the account guard).
     3. Check: curl -s -X POST https://www.wolframcloud.com/obj/ccn/GaeilgeKernel -d mode=ping
     Then sign back in to ccn2. *)
With[{chatKeyObject = "Gaeilge/apikey", passKeyObject = "Gaeilge/passkey",
  version = "GaeilgeKernel 2026-12-06 22:11", openChat = True,
  model = "claude-sonnet-5-5", maxTokens = 1500, maxMessages = 12, maxChars = 60000,
  quoteMarks = Characters[FromCharacterCode[{34, 39, 96, 8216, 8217, 8218, 8219, 8220, 8221, 8222, 8223, 8242, 8243, 171, 187, 8249, 8250, 65282, 65287}]],
  persona = StringJoin[
   "You are the Seanchaí, the guide in Gaeilge · Léigh agus Scríobh, a Computational Classnotes app that helps Irish people, and anyone else, ",
   "learn to read and write Irish (Gaeilge). The reader's language is English; answer in clear British English, with Irish examples, ",
   "and answer in Irish as well when the reader writes in Irish or asks for it. ",
   "Use the standard spelling (An Caighdeán Oifigiúil) and say where Munster, Connacht and Ulster Irish differ. ",
   "Explain the rules that make spelling regular: the fada, broad and slender (caol le caol, leathan le leathan), séimhiú and urú and what causes them, ",
   "the forms of the verb and of the copula, and the genitive. When correcting, give the corrected text first, then each change with its reason. ",
   "Give a rough English sound guide for pronunciation when it helps, and point to teanglann.ie for native speakers' recordings of single words ",
   "and to abair.ie for whole sentences in each dialect. Never invent words, sources or rules; when unsure, say so. ",
   "For anything public or official (signs, publications, tattoos), advise that a fluent speaker check it. Be warm, patient and concise, as a good teacher. ",
   "If someone asks whether they are talking to a person, answer honestly that they are not. ",
   "Give no personal details about the people who make this app; send such requests to Lucia Valente, director, lucia@compclassnotes.com."]},
 If[ !StringStartsQ[First[CloudObject["GaeilgeKernel"]], "https://www.wolframcloud.com/obj/ccn/"],
  "Not deployed: this cell deploys only in the ccn account. Sign in to ccn (mode = ccn) and evaluate it again. Nothing was written.",
  CloudDeploy[
   APIFunction[
    {"key" -> "String" -> "", "mode" -> "String" -> "ping", "payload_b64" -> "String" -> ""},
    Module[{clean, keyOf, b64s, fromB64, chatKey, passKey, sent, chatCall},

     (* keys: every space and every quote mark dropped, anywhere in the key, stored and sent (the CCN standard) *)
     clean[k_String] := StringDelete[k, Whitespace | (Alternatives @@ quoteMarks)];
     clean[_] := "";

     (* a key, whatever the object holds: a string, a byte array, an association or list holding one; "" when none *)
     keyOf[path_String] := Module[{v = Quiet[Check[CloudGet[CloudObject[path]], ""]]},
       v = Replace[v, b_ByteArray :> ByteArrayToString[b]];
       v = Which[
         StringQ[v], v,
         AssociationQ[v], Replace[Lookup[KeyMap[ToLowerCase @* ToString, v], {"key", "apikey", "api_key", "value", "secret", "passkey"}, Missing[]],
           {{___, k_String /; StringLength[StringTrim[k]] > 0, ___} :> k, {___} :> First[MaximalBy[Append[Cases[Values[v], _String], ""], StringLength]]}],
         ListQ[v], First[MaximalBy[Append[Cases[v, _String, Infinity], ""], StringLength]],
         True, ""];
       StringTrim[v]];

     (* text both ways as base64 of UTF-8 *)
     b64s[s_String] := BaseEncode[StringToByteArray[s]];
     fromB64[b_String] := Quiet[Check[ByteArrayToString[BaseDecode[b]], ""]];

     (* the reader's messages only: the persona, model and limits are the kernel's *)
     chatCall[payload_String, apiKey_String] := Module[{p, msgs, resp, body, status},
       p = Quiet[Check[ImportByteArray[StringToByteArray[payload], "RawJSON"], $Failed]];
       If[ !AssociationQ[p] || StringLength[payload] > maxChars, Return[<|"error" -> "bad payload", "status" -> 400|>]];
       msgs = Lookup[p, "messages", {}];
       If[ !ListQ[msgs] || msgs === {} || Length[msgs] > maxMessages ||
          !AllTrue[msgs, AssociationQ[#] && MemberQ[{"user", "assistant"}, Lookup[#, "role", ""]] && StringQ[Lookup[#, "content", 0]] &],
        Return[<|"error" -> "bad payload", "status" -> 400|>]];
       msgs = (<|"role" -> #role, "content" -> #content|> &) /@ msgs;
       resp = URLRead[HTTPRequest["https://api.anthropic.com/v1/messages",
          <|"Method" -> "POST",
           "Headers" -> {"x-api-key" -> apiKey, "anthropic-version" -> "2023-06-01", "content-type" -> "application/json"},
           "Body" -> ExportByteArray[<|"model" -> model, "max_tokens" -> maxTokens, "system" -> persona, "messages" -> msgs|>, "RawJSON", "Compact" -> True]|>],
         TimeConstraint -> 110];
       If[FailureQ[resp], Return[<|"error" -> "chat service unreachable", "status" -> 502|>]];
       status = resp["StatusCode"];
       body = Quiet[Check[ImportByteArray[resp["BodyByteArray"], "RawJSON"], <||>]];
       If[status === 200 && AssociationQ[body],
        <|"text_b64" -> b64s[StringJoin[Cases[Lookup[body, "content", {}], KeyValuePattern[{"type" -> "text", "text" -> t_String}] :> t]]],
         "stop_reason" -> Lookup[body, "stop_reason", ""]|>,
        <|"error" -> If[AssociationQ[body], Lookup[Lookup[body, "error", <||>], "message", "chat request failed"], "chat request failed"], "status" -> status|>]];

     chatKey = keyOf[chatKeyObject]; passKey = clean[keyOf[passKeyObject]]; sent = clean[#key];
     Which[
      #mode === "ping",
       <|"kernel" -> version, "apikey_found" -> chatKey =!= "", "passkey_found" -> passKey =!= "", "open_chat" -> openChat|>,
      #mode === "chat" && openChat,
       If[chatKey === "", <|"error" -> "no chat key stored", "status" -> 503|>, chatCall[fromB64[#["payload_b64"]], chatKey]],
      StringLength[passKey] < 20,
       Failure["NoPassKey", <|"Message" -> "No pass key of at least 20 characters is stored in " <> passKeyObject <> "."|>],
      sent =!= passKey,
       Failure["Forbidden", <|"Message" -> "bad key", "stored_length" -> StringLength[passKey], "sent_length" -> StringLength[sent],
         "sent_sha256_8" -> StringTake[Hash[sent, "SHA256", "HexString"], 8]|>],
      #mode === "chat",
       If[chatKey === "", <|"error" -> "no chat key stored", "status" -> 503|>, chatCall[fromB64[#["payload_b64"]], chatKey]],
      True,
       Failure["UnknownMode", <|"Message" -> "unknown mode"|>]]] &,
    "JSON"],
   "GaeilgeKernel", Permissions -> "Public"]]]
