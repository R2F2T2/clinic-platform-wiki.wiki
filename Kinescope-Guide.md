# 🎥 Подготовка и публикация видеоматериалов (Kinescope)

Раздел предназначен для настройки проекта на видеоплатформе [Kinescope](https://kinescope.ru/), загрузки видеозаписей, включения DRM-защиты и получения ID видео для привязки к Платформе.

---

## 📑 Содержание
* [Пошаговая инструкция для администратора](#-пошаговая-инструкция-для-администратора)
  * [Как настроить проект и загрузить видео в Kinescope](#-как-настроить-проект-и-загрузить-видео-в-kinescope)

---

## 📖 Пошаговая инструкция для администратора

### ➕ Как настроить проект и загрузить видео в Kinescope

* **Шаг 1.** Перейдите на сайт [Kinescope](https://kinescope.ru/) и авторизуйтесь под рабочей учетной записью.
* **Шаг 2.** Зайдите в нужное **Пространство** или создайте новое.
* **Шаг 3.** Перейдите во вкладку **Каталог** и нажмите иконку **➕** для создания нового проекта.
<p align="center">
  <img src="https://raw.githubusercontent.com/wiki/R2F2T2/clinic-platform-wiki/images/kinescope-add-new-project.png" alt="Вкладка Каталог" style="max-width: 100%; height: auto;" />
</p>

* **Шаг 4.** В модальном окне **«Новый проект»** введите наименование в поле **«Название»**, а в выпадающем списке **«Где можно показывать плеер?»** выберите значение **«На указанных доменах»**.
<p align="center">
  <img src="https://raw.githubusercontent.com/wiki/R2F2T2/clinic-platform-wiki/images/Kiinescope-new-project-modal.png" alt="Модальное окно Новый проект" style="max-width: 100%; height: auto;" />
</p>

* **Шаг 5.** В модальном окне **«Домены»** введите домен Платформы (например, `https://clinicplatform.r2t2f2.ru/`) и нажмите клавишу **Enter**. После активации кнопки нажмите **«Добавить»**.
<p align="center">
  <img src="https://raw.githubusercontent.com/wiki/R2F2T2/clinic-platform-wiki/images/kinescope-add-domain-modal.png" alt="Модальное окно Домены" style="max-width: 100%; height: auto;" />
</p>

* **Шаг 6.** В окне **«Новый проект»** нажмите **«Создать проект»** для перехода в рабочую область проекта.
* **Шаг 7.** В верхнем правом углу нажмите кнопку **«Новый»** и выберите пункт **«Загрузить файл»** (или **«Загрузить папку»**).
<p align="center">
  <img src="https://raw.githubusercontent.com/wiki/R2F2T2/clinic-platform-wiki/images/kineskope-add-new-file-menu.png" alt="Меню добавления файла" style="max-width: 100%; height: auto;" />
</p>

* **Шаг 8.** Выберите видеофайл, нажмите **«Открыть»** и дождитесь завершения процесса загрузки и обработки.
<p align="center">
  <img src="https://raw.githubusercontent.com/wiki/R2F2T2/clinic-platform-wiki/images/kinescope-list-video.png" alt="Список видео" style="max-width: 100%; height: auto;" />
</p>

* **Шаг 9.** Двойным щелчком по строке загруженного файла откройте параметры видеозаписи:
  * Убедитесь, что домен Платформы присутствует в списке разрешенных.
  * Скопируйте **ID видео**.

  > ⚠️ **Внимание:** Скопируйте именно **ID видео** (буквенно-цифровой код), а не полную ссылку из строки браузера.

<p align="center">
  <img src="https://raw.githubusercontent.com/wiki/R2F2T2/clinic-platform-wiki/images/Kineskope-copy-URL.png" alt="Настройки видео и скопированный ID" style="max-width: 100%; height: auto;" />
</p>

* **Шаг 10.** Запустите воспроизведение видео и зафиксируйте его хронометраж (длительность).
<p align="center">
  <img src="https://raw.githubusercontent.com/wiki/R2F2T2/clinic-platform-wiki/images/Kinescope-duration.png" alt="Просмотр длительности видео" style="max-width: 100%; height: auto;" />
</p>

* **Шаг 11.** Перейдите в Административную панель Платформы в окно создания или редактирования продукта типа **«Запись»**:
  * Заполните поле **«Длительность»**.
  * Вставьте скопированный **ID видео** из Kinescope.
  * Нажмите кнопку **«Создать продукт»** (или **«Сохранить»**).
<p align="center">
  <img src="https://raw.githubusercontent.com/wiki/R2F2T2/clinic-platform-wiki/images/Create-new-recording-modal.png" alt="Модальное окно создания видеозаписи" style="max-width: 100%; height: auto;" />
</p>

* **Шаг 12.** Подтвердите сообщение системы об успешном сохранении.