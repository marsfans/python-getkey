var forge = require('node-forge');
function mg_url(song_id,type) {
    const k = '4ea5c508a6566e76240543f8feb06fd457777be39549c4016436afda65d2330e';
    // type parameter for music quality: 1: normal, 2: hq, 3: sq, 4: zq, 5: z3d
    const plain = forge.util.createBuffer(`{"copyrightId":"${song_id}","type":${type},"auditionsFlag":0}`);
    const salt = forge.random.getBytesSync(8);
    const derivedBytes = forge.pbe.opensslDeriveBytes(k, salt, 48);
    const buffer = forge.util.createBuffer(derivedBytes);
    const key = buffer.getBytes(32);
    const iv = buffer.getBytes(16);

    const cipher = forge.cipher.createCipher('AES-CBC', key);
    cipher.start({ iv });
    cipher.update(plain);
    cipher.finish();
    const output = forge.util.createBuffer();
    output.putBytes('Salted__');
    output.putBytes(salt);
    output.putBuffer(cipher.output);
    const aesResult = forge.util.encode64(output.bytes());

    const publicKey = '-----BEGIN PUBLIC KEY-----\nMIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC8asrfSaoOb4je+DSmKdriQJKW\nVJ2oDZrs3wi5W67m3LwTB9QVR+cE3XWU21Nx+YBxS0yun8wDcjgQvYt625ZCcgin\n2ro/eOkNyUOTBIbuj9CvMnhUYiR61lC1f1IGbrSYYimqBVSjpifVufxtx/I3exRe\nZosTByYp4Xwpb1+WAQIDAQAB\n-----END PUBLIC KEY-----';
    const secKey = encodeURIComponent(forge.util.encode64(forge.pki.publicKeyFromPem(publicKey).encrypt(k)));
    const data= encodeURIComponent(aesResult);
    return {data,secKey};
    // console.log(encodeURIComponent(aesResult))
    // console.log(encodeURIComponent(secKey))
}
// const cop=mg_url(69987100350,1)
// const target_url = `https://music.migu.cn/v3/api/music/audioPlayer/getPlayInfo?dataType=2&data=${cop['data']}&secKey=${cop['secKey']}`;
// console.log(target_url)
// const https = require('https');

// var options={
//     hostname:'music.migu.cn',
//     path:`/v3/api/music/audioPlayer/getPlayInfo?dataType=2&data=${cop['data']}&secKey=${cop['secKey']}`,
//     headers:{
//         'referer':'https://music.migu.cn/v3/music/player/audio?from=migu',
//         'cookie':'mg_uem_user_id_9fbe6599400e43a4a58700a822fd57f8=36081c10-3f20-4da0-b25b-3217e94aa316; cookieId=uCs6ViUvnHr7c2dj_mfEdQ7gV4S3jLv1647558979413; w8zbrxVeBDxhS=5RzPlAjruJSXbDrlQMSYfS1gMPB5tYWeBXlVlsvI0UUpznyLwSIOgxs47wCD0479OyCyfi4cmhXuMNGhrAkC76a; w8zbrxVeBDxhO=5wyuIy0h1Jy1KhZXM7NDdHlKq2_eK.CUrET1cWQqr4D2_u9lYbOTeBAlzxKyLrKbnjOBkmy6msGw2ywVkUHl03q; migu_cookie_id=3a69515d-2939-4139-8540-9a9a2381fba6-n41680398163411; idmpauth=true@passport.migu.cn; migu_music_status=true; migu_music_uid=91210225557; migu_music_avatar=%252F%252Fcdnmusic.migu.cn%252Fv3%252Fstatic%252Fimg%252Fcommon%252Fheader%252Fdefault-avatar.png; migu_music_nickname=%E5%92%AA%E5%92%95%E9%9F%B3%E4%B9%90%E7%94%A8%E6%88%B7; migu_music_level=0; migu_music_credit_level=3; migu_music_platinum=0; migu_music_msisdn=Sj10SSyv%2B5G5hcycCXupog%3D%3D; migu_music_email=; migu_music_passid=418570083274107609; migu_music_sid=s%3ANEk-WFTT9uAwLp3RxQztza3I6f_LZYzg.2EZOe7dn7FqvdLP3SZaiArAHNn0KDENyxC5JkricjZg; player_stop_open=0; playlist_adding=1; addplaylist_has=1; audioplayer_new=1; add_play_now=1; audioplayer_open=1; playlist_change=0; audioplayer_exist=1; WT_FPC=id=2d3e67255394a28270b1647558962799:lv=1680412733449:ss=1680412672281'
//     }
// };

// var data = https.get(options, (response) => {
//   let todo = '';

//   // called when a data chunk is received.
//   response.on('data', (chunk) => {
//     todo += chunk;
//   });

//   // called when the complete response is received.
//   response.on('end', () => {
//     console.log(JSON.parse(todo));
//   });

// }).on("error", (error) => {
//   console.log("Error: " + error.message);
// });