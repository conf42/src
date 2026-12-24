# A video editor inside your Android app, in five steps and one SDK

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/huawei-video-editor-kit-five-steps

In short: Giovanni Laquidara (Huawei) at Conf42 Mobile 2022 on adding video editing to an Android app with HMS Core Video Editor Kit, from setup to timelines

Building video editing into an Android app from scratch means timelines, codecs, effects and a UI people can actually use. At Conf42 Mobile 2022, Giovanni Laquidara, Developer Advocate at Huawei, showed the shortcut his employer sells: HMS Core Video Editor Kit, which gets a working editor screen into an app in five steps, plus a lower-level SDK for teams that want their own UI.

To be clear about scope: this is a vendor walkthrough of Huawei's own kit. Laquidara says it runs on Android smartphones from Android 7 up, not only Huawei devices.

## Why would an app need an editor at all?

His starting point is that video is now the main content on phones, and the videos people share are rarely raw recordings: they add stickers, sound effects and text. Standalone editors exist, the social apps build their own, and Laquidara argues the Android editors on Google Play often lag behind their iOS counterparts because the work is hard. A drop-in kit is his answer for teams that want editing as a feature rather than a product.

## What are the five steps?

Before step one there is a prerequisite: a Huawei ID and access to the AppGallery Connect developer console, which he says takes a couple of days.

1. **Console setup.** Create the app in AppGallery Connect, enable Video Editor Kit under Manage APIs, note your API key, and download `agconnect-services.json`, the configuration file that plays the same role as Google's services JSON.
2. **Gradle.** Add Huawei's Maven repository and the AppGallery Connect plugin to the project build file, then apply the plugin and add the Video Editor UI SDK as a dependency in the app build file.
3. **Permissions.** The list looks long, and he explains each one: internet because the kit is API-based, external storage read and write to import material and export the result, microphone to record voice-over, and vibrate, which is how the editor tells users they dropped a sticker or text outside the allowed area.
4. **Export callback.** A mandatory `MediaExportCallback`, so the SDK knows what to do once a video is exported. His sample just logs.
5. **Launch.** Set a license ID (an identifier for your user, which you can use to assign quotas; a random UUID works for a demo), set the API key, register the callback, and launch the editor activity.

The result is a full editor screen: import clips, arrange them on a timeline, add stickers, effects and text, then export.

## Can you change what users see?

Partly, from the console. Stickers, effects and other material come from Huawei's library, and the Video Editor Kit section of AppGallery Connect lets you choose which are available to your users. Custom material was not supported yet. Giovanni Laquidara said at Conf42 Mobile 2022: "But you still cannot upload your own resources." No custom PNG or GIF stickers; he described that as a future feature.

## And if the stock UI does not fit?

That is what the second SDK is for, which Huawei calls the fundamental capability SDK. Swap the UI dependency for the plain video editor SDK and you get the engine without the screens. The structure is worth knowing even if you never touch this kit, because it is how most editing engines are shaped:

- A `HuaweiVideoEditor` object, created once and initialised with its environment, attached to a layout of your own (a LinearLayout is enough) as its display.
- A timeline inside it, made of lanes: a video lane for clips, images and transitions, an audio lane for music and sound, a sticker lane for stickers and text, and effect lanes for sound and video effects.
- Append methods on each lane to add your own assets, playback control with a play callback and a play-timeline call taking start and end times, and an export manager that writes the final file with the properties you choose.

Both flavours are in Huawei's HMS Core GitHub organisation as a video editor demo, with the UI demo and the SDK demo in separate directories.

## Who should watch?

Android developers who need video editing as a feature, not as their core product, and are fine with a Huawei account and a Huawei-hosted service behind it. If you want to understand editing internals, the lane-based timeline model is the useful part; the rest is setup.

## Related Conf42 talks

- Martin Alvarez-Espinar, also from Huawei, on [Quick Apps and frictionless UX](https://www.conf42.com/JavaScript_2021_Martin_AlvarezEspinar_Quick_Apps_frictionless_UX) at Conf42 JavaScript 2021.
- Dmitriy Kovalenko on [programmatic videos](https://www.conf42.com/Rustlang_2022_Dmitriy_Kovalenko_programmatic_videos) at Conf42 Rustlang 2022.
- Ahmed Tikiwa on [migrating a large app to Jetpack Compose](https://www.conf42.com/Mobile_2022_Ahmed_Tikiwa_xml_transforming_large_app_jetpack_compose), also at Conf42 Mobile 2022.

[Watch Giovanni Laquidara's talk](https://www.conf42.com/Mobile_2022_Giovanni_Laquidara_develop_video_editing_app_in_5_steps)

[Watch the talk on YouTube](https://youtu.be/QTSVYFubJ9c).

## Watch the talk

[Develop a Video Editing app in 5 simple steps](https://www.conf42.com/Mobile_2022_Giovanni_Laquidara_develop_video_editing_app_in_5_steps) at Conf42 Mobile 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
