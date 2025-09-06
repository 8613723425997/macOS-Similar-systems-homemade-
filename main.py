#include <QApplication>
#include <QWidget>
#include <QVBoxLayout>
#include <QLabel>
#include <QPushButton>
#include <QStyle>

// 模拟 macOS 风格的安装界面窗口
int main(int argc, char *argv[]) {
    QApplication app(argc, argv);

    // 主窗口（无边框，模拟 macOS 风格）
    QWidget window;
    window.setWindowTitle("macOS 安装");
    window.setFixedSize(600, 400); // 窗口大小
    window.setStyleSheet("background-color: #f5f5f5; border-radius: 12px;"); // 浅灰背景 + 圆角

    // 布局（垂直排列元素）
    QVBoxLayout *layout = new QVBoxLayout(&window);
    layout->setSpacing(20); // 元素间距
    layout->setContentsMargins(40, 40, 40, 40); // 边距

    // 1. 苹果图标
    QLabel *logo = new QLabel;
    logo->setPixmap(QPixmap("apple_logo.png").scaled(64, 64, Qt::KeepAspectRatio)); // 假设已有图标文件
    logo->setAlignment(Qt::AlignCenter);
    layout->addWidget(logo);

    // 2. 标题文字
    QLabel *title = new QLabel("安装 macOS");
    title->setStyleSheet("font-size: 24px; color: #333; font-weight: 500;");
    title->setAlignment(Qt::AlignCenter);
    layout->addWidget(title);

    // 3. 说明文字
    QLabel *desc = new QLabel("准备安装 macOS 到您的电脑。点击“继续”开始。");
    desc->setStyleSheet("font-size: 14px; color: #666;");
    desc->setAlignment(Qt::AlignCenter);
    layout->addWidget(desc);

    // 4. 继续按钮（macOS 风格）
    QPushButton *continueBtn = new QPushButton("继续");
    continueBtn->setStyleSheet("background-color: #0071e3; color: white; "
                              "border-radius: 6px; padding: 8px 16px; "
                              "font-size: 14px;");
    continueBtn->setFixedWidth(120);
    layout->addWidget(continueBtn, 0, Qt::AlignCenter);

    // 显示窗口
    window.show();
    return app.exec();
}
