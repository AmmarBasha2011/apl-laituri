# مكتبة laituri للغة APL

مكتبة laituri للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `laituri`.

## التثبيت

```
عمار مكتبة تحميل laituri
```

أو من داخل مشروعك:

```apl
استورد laituri
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `laituri`، فلازم تكون متسطبة:

```
pip install laituri
```

## الكلمات اللي بتضيفها

**22 عنصراً عربياً** (الدوال: 20، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليتوري_دوكير_كريدينتيال_ماناجير_جلب_كريدينتيال_ماناجير` | `laituri.docker.credential_manager.get_credential_manager` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_دوكير_ف_1_جلب_دوكير_كوماند` | `laituri.docker.credential_manager.docker_v1.get_docker_command` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_دوكير_ف_1_دوكير_ف_1_كريدينتيال_ماناجير` | `laituri.docker.credential_manager.docker_v1.docker_v1_credential_manager` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_دوكير_ف_1_دوكير_لوجاوت` | `laituri.docker.credential_manager.docker_v1.docker_logout` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_دوكير_ف_1_دوكير_لوجين` | `laituri.docker.credential_manager.docker_v1.docker_login` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_دومي_جلب_دومي_كريدينتيال_ماناجير` | `laituri.docker.credential_manager.dummy.get_dummy_credential_manager` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_دومي_دومي_كريدينتيال_ماناجير` | `laituri.docker.credential_manager.dummy.dummy_credential_manager` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_ريجيستري_كريدينتيالس_رد_نداء_ف_1_ريجيستري_كريدينتيالس_رد_نداء_ف_1_كريدينتيال_ماناجير` | `laituri.docker.credential_manager.registry_credentials_callback_v1.registry_credentials_callback_v1_credential_manager` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_ريجيستري_كريدينتيالس_رد_نداء_ف_1_فيتش_دوكير_كريدينتيالس` | `laituri.docker.credential_manager.registry_credentials_callback_v1.fetch_docker_credentials` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_يرورس_ECR_لوجين_فيليد` | `laituri.docker.credential_manager.errors.ECRLoginFailed` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_يرورس_دوكير_لوجين_فيليد` | `laituri.docker.credential_manager.errors.DockerLoginFailed` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_يرورس_رد_نداء_فيليد` | `laituri.docker.credential_manager.errors.CallbackFailed` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_يرورس_رد_نداء_فيليد_جلب_رد_نداء_ريسبونس` | `laituri.docker.credential_manager.errors.CallbackFailed.get_callback_response` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_يرورس_ينفاليد_دوكير_كوماند` | `laituri.docker.credential_manager.errors.InvalidDockerCommand` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_يكر_ويث_رول_ف_1_جلب_رول_كريدينتيالس_فروم_ينستانك_ميتاداتا` | `laituri.docker.credential_manager.ecr_with_role_v1.get_role_credentials_from_instance_metadata` | دالة |
| `ليتوري_دوكير_كريدينتيال_ماناجير_يكر_ويث_رول_ف_1_يكر_ويث_رول_ف_1_كريدينتيال_ماناجير` | `laituri.docker.credential_manager.ecr_with_role_v1.ecr_with_role_v1_credential_manager` | دالة |
| `ليتوري_وتيلس_إعادة_محاولة_إعادة_محاولة` | `laituri.utils.retry.retry` | دالة |
| `ليتوري_وتيلس_إعادة_محاولة_ماك_ريترينج` | `laituri.utils.retry.make_retrying` | دالة |
| `ليتوري_وتيلس_يماجيس_جلب_يماج_هوستنام` | `laituri.utils.images.get_image_hostname` | دالة |
| `ليتوري_يرورس_ليتوري_خطأ` | `laituri.errors.LaituriError` | دالة |
| `ليتوري_سيتينجس_دوكير_كوماند` | `laituri.settings.DOCKER_COMMAND` | ثابت |
| `ليتوري_سيتينجس_دوكير_مهلة` | `laituri.settings.DOCKER_TIMEOUT` | ثابت |
