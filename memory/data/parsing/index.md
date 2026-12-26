# data/parsing

JSON 与 XML 解析：打包资源的字段必填与空值语义，源解析器（如 Gson）的标量宽松转换与源数据实际类型，接口响应容器 Bean 的取值层级，自写 fromJson 的运行期类型收窄，以及 @ohos.xml 拉取解析的回调顺序与命名空间作用域，org.json 构造的宽松语法与取值类型校验；org.json 与 Gson 写侧（put(null) 删键、“/”转义；Gson 键序、省略 null 与 HTML 转义）与读侧取值强转；自写标签扫描器用不带 g/y 标志的正则从偏移查找时的 lastIndex 语义

[上一级](../index.md)

## 本级经验

- [为源模型自写持久化记录与 JSON 写读时，字段全集按源端序列化方式取，写出与解析用同一元素形态](lesson-323138f5663ba2c476ba.lesson.md)
  - 时机：数据层实现阶段，为源端模型新建持久化记录类、编写其 JSON 写出与解析（含照搬工程已有存储写法、复用他人写的持久化门面）时；规格提取阶段写序列化字段映射表时
  - 情境：源端用反射整对象写 JSON（自写的反射序列化工具，或 Gson 这类按字段反射的库），模型里有不在构造参数中、只在特定流程使用的辅助字段（如重排后找回位置的正文锚点）；或源端把每条记录作为 JSON 对象存进档案，目标改用一个 JSON 数组字符串整体保存，并参照了工程里“数组元素为 JSON 字符串”的已有写法；运行时读取先走会话缓存，只有冷启动才真正反序列化。
- [备份/导出 JSON 按 org.json 或 Gson 库语义序列化（null 删键或省略、“/”与 HTML 转义），不用 JSON.stringify](lesson-0caaa4efc70dad90a15f.lesson.md)
  - 时机：规格提取与数据层实现阶段，把源端用 JSONObject.put、JSONArray.toString(n) 或 Gson.toJson 生成的备份、导出或请求 JSON 写成目标契约与序列化代码时；以及为 Gson 读写的备份、导出文件写键名契约和导入解析时
  - 情境：源端 serialize() 对可空值直接 put（如 put(key, steps?.serialize())、put(key, time)），再以 JSONObject/JSONArray 的 toString() 或 toString(indent) 写文件；对应 Kotlin 字段声明为可空；目标准备用 DTO 加 JSON.stringify(obj, null, n) 输出，规格可能写“null 字段输出 JSON null（键保留）”。也包括源端以 Gson 反射序列化实体（new Gson().toJson(obj)，未调 serializeNulls/disableHtmlEscaping），目标手写 toJson 或照抄标注为推断的示例 JSON。也包括 Gson 读写的备份、导出文件要和原版应用互通，而源端 release 构建开了 R8 混淆（isMinifyEnabled=true）、模型字段没有 @SerializedName。
  - 例外：“/”一律写成“\\/”是安卓系统自带 org.json 的行为；源端是纯 JVM 模块、依赖的是 Maven 上的 org.json:json 时，put 的值为 null 同样删键，但“/”只在紧跟“&lt;”时才转义——先确认源端实际用的是哪一份实现，再定转义规则。Gson 反射序列化默认跳过 transient 与 static 字段，字段带 @SerializedName 时键名取注解值，源端注册了 TypeAdapter / JsonSerializer 或字段带 @JsonAdapter 时由它们决定输出；这些字段照源端的定义输出，不按字段名和反射默认规则重写。
- [显式 JSON 解码器按源解析器的接受范围和源数据的实际类型定规则：Gson 默认的数字与字符串互转要保留](lesson-871d3751cadde6dda1dc.lesson.md)
  - 时机：数据层与网络层实现阶段，把 Retrofit+Gson 的 Bean、响应壳或预置 JSON 资产的读取翻译成 ArkTS 显式解码器时
  - 情境：源端由 Gson 把 JSON 填进 Int/String 字段，或预置资产用字符串存放数值（"id": "43831"）；目标仓库提供只接受单一 typeof 的严格解码函数（string()/number() 类型不符即抛错），真实响应样例尚未采集，规格只写了“Gson → 显式 decoder、显式校验字段”。
  - 例外：源端对该字段确实以类型不符为错误（例如源码显式校验并走失败分支），此时保留严格校验；源端为该类型注册了 TypeAdapter / JsonDeserializer，或字段带 @JsonAdapter 时，接受范围由那份实现决定：照它写转换规则，不套用 Gson 默认的数字与字符串互转
- [源端用 URLSearchParams.get 读 query 时，手写取值按表单编码：值先把 '+' 换成空格再 decodeURIComponent](lesson-83ce396a8881f15c44ad.lesson.md)
  - 时机：功能实现阶段，把源端 URLSearchParams（或其他按表单编码读取 query 的 API）改写为目标端手写取值函数时
  - 情境：源端用 new URLSearchParams(location.search).get(key) 读取深链或 URL query 参数（如预填标题、日期）；目标端不复用等价 API，而是手写 split('&amp;')/split('=') 加 URI 解码。
  - 例外：先确认源端的取值 API 真按表单编码解码再换 '+'：安卓 Uri.getQueryParameter 会把 '+' 解成空格，但同一个类的 getQueryParameters（复数）和 Uri.decode 只做百分号解码、'+' 原样保留——源端用后两者时手写取值不换 '+'，只做 decodeURIComponent。
- [源端访问解包后对象的字段时，先确定目标 res.data 对应哪一层类型，再逐层写取值键](lesson-dc5c370e370c2be803c1.lesson.md)
  - 时机：数据层服务实现阶段，把源端 Retrofit/Gson 响应 Bean 的字段访问路径翻译成目标端对原始 JSON 的逐键取值时；页面回调依赖服务层解析产出的 success、errorCode 等字段，准备给出“逐行一致”的复核结论时
  - 情境：源端 success 回调已把 BaseResponse&lt;T&gt; 解包成 T，业务代码写 result.data?.xxx；T 本身是含 data 字段的容器 Bean（如 {total, data:{…}}）；目标网络层把响应 data 原样返回，服务层用 getObject/getArray 按键手动取值。
  - 例外：少一层只发生在源端回调已把信封解包、且 T 自身又含 data 字段时；源端回调拿到的是未解包的信封（result 就是 BaseResponse&lt;T&gt;）时，result.data.xxx 和目标 res.data.xxx 是同一层，照原路径取值，不要再多加一层 getObject(…, 'data')。
- [用 @ohos.xml 重建 SAX 开始事件或按命名空间取 feed 字段时，组装与回调顺序无关，设 ignoreNameSpace:true 自建命名空间作用域](lesson-447985a4376146f6d9f2.lesson.md)
  - 时机：实现阶段，用 XmlPullParser 的 token 与属性分离回调重建 namespace-aware 开始事件（本元素属性与命名空间 URI）时；自写 RSS/Atom 解析、按命名空间 URI 取 iTunes 等扩展字段时
  - 情境：源 SAX/XmlPullParser 在开始标签读取本元素属性并按 uri 加前缀分发命名空间；目标用 tokenValueCallbackFunction 与 attributeWithTagCallbackFunction 两路回调，SDK 声明未写两路回调先后，也未保证 getNamespace() 给出元素 URI。 也包括源端由 ROME 等库按命名空间模块取扩展字段（iTunes image、category、duration），目标自写 token 树与字段映射；真实公开 feed 的根元素常并列声明多个 xmlns 前缀。
- [用原生解析器替代 ROME 等订阅解析库时，按库转换器复现派生字段与缺失回退：RSS 单集 uri 取 guid，缺失时取 link](lesson-9d50b3c3fb70649d2cbe.lesson.md)
  - 时机：数据层实现阶段，用 XmlPullParser 自写 RSS/Atom 映射替代源端订阅解析库，确定单集标识等派生字段的取值与缺失处理时
  - 情境：源端经 ROME 的 SyndFeedInput 得到 SyndEntry，直接用 uri 等派生属性填模型（如 Episode.uri = entry.uri）；目标没有该库；规格只写到库属性名并要求输出同一语义域；任一单集转换失败会让整份订阅返回错误。
- [用手写或容错 XML 解析替代源端整体校验的解析库读取导入文件时，写库前补齐库的良构与结构校验，不过就整体失败、不写库](lesson-761d1dccd6fcf983e772.lesson.md)
  - 时机：数据层实现阶段，目标没有等价解析库、改用手写或容错 XML 解析实现文件导入（如 OPML 订阅导入），决定写库前如何判定文件有效时；规格指定平台严格解析器、实现者准备改用手写解析时
  - 情境：源端用整体解析的库读取导入文件（如 OPML 解析库），标签未闭合、文件提前结束、根元素或必需属性与子元素不符时抛异常，解析返回后才逐组写库；目标改用按已读部分返回树的手写或容错 XML 读取器，或在任意层查找节点的宽松取法，再把解析出的分组和条目批量写入数据库。
  - 例外：源端所用解析库本身就按已读部分返回、不对残缺文件抛错时，照源库的接受范围实现，不额外收紧
- [翻译源端 JSON 解析时按源解析器与取值 API 的语义定规则：安卓自带 org.json 的 getString 对 JSON null 返回 "null"、缺键才抛，JSONObject 构造接受的语法比 JSON.parse 宽](lesson-5034b56be6fd828164c9.lesson.md)
  - 时机：实现阶段把源端 JSON 解析函数翻成 ArkTS 手写解析器、决定各字段必填与空值处理时；把 org.json 读取导入文件的逻辑映射为 JSON.parse 并写失败验收时
  - 情境：源端用 Android org.json 的 getString 等读取打包 JSON 资源；对应 Kotlin 数据类字段声明为非空 String；目标解析器任一字段校验失败就让整页进入加载失败。也包括源端用 new JSONObject(text) 与 getJSONObject、getString 读取导入文件，规格把它写成“JSON.parse 加显式 class、纯语言构造”，失败条目只列非法 JSON、缺键与空集合。也包括源端 toRecipe、fromJson 一类函数用 getString/getInt/getJSONArray 读备份或许可数据，数据中有 "description": null 一类值；目标准备用 as string 直取、把 null 或缺键的数组读成空数组，或写成“非字符串即抛”的取值函数。
  - 例外：以上取值语义是安卓系统自带 org.json 的；源端是纯 JVM 模块、依赖的是 Maven 上的 org.json:json 时，getString 遇到不是字符串的值（含 JSON null 和数字）直接抛错、不转成字符串——先确认源端实际用的是哪一份实现，再定规则。源端用 optString、optInt、optJSONArray 等 opt 系列取值时不抛错：缺键或转换不了时返回给定的缺省值（optString 不给缺省值时为空串，optJSONArray、optJSONObject 返回 null），optString 遇 JSON null 时，安卓自带实现同样得到 "null"，Maven 版 org.json:json 返回给定的缺省值（不给时为空串）；这类读取照 opt 的缺省规则写，目标里与之对应的缺省值兜底是对的，不套 get 系列的抛错规则改掉。
- [自写 XML 扫描器从偏移起用正则查找时：不带 g/y 标志的 exec 忽略 lastIndex，改在后缀上匹配再加回偏移，并校验游标前进](lesson-d1f67b68bdc7ecc0e9f6.lesson.md)
  - 时机：解析器实现阶段，用 ArkTS 自写 XML、RSS/Atom 等格式的标签扫描，查找函数接收起始偏移、调用方按返回位置循环收集条目时
  - 情境：目标没有源端解析库的等价物，自写扫描器用 RegExp 查开始与结束标签；查找函数带起始偏移参数，实现里把偏移赋给正则的 lastIndex 再调用 exec，正则只带 i 等标志；调用方的收集循环按命中位置推进游标。
- [自写 fromJson 从宽类型输入取值时用 typeof/instanceof 收窄：as 只是编译期断言，?? 只兜底缺失与 null](lesson-2622bc32995ac62389c3.lesson.md)
  - 时机：数据模型实现阶段，为迁移实体编写 fromJson 反序列化方法、确定字段取值与默认值时
  - 情境：ArkTS 模型的 fromJson 接收 Record&lt;string, Object&gt; 等宽类型输入，字段声明为 number/string/boolean 并带默认值；源端是强类型 data class（Int/Long/Boolean 字段），没有可照搬的序列化代码，由目标自行补写。
  - 例外：源端经 Gson 等解析器填充并容忍数字与字符串互转时，按源解析器的接受范围转换（见本主题 Gson 标量宽松转换的经验），不一律回落默认值；源端用 Moshi、kotlinx.serialization 等严格解码器，类型不符或必需字段缺失就抛错时，类型不符的结果照源端的失败处理写（报错、跳过该条或保留旧值），不改成回落默认值后继续
