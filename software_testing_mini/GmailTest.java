package tests;

import org.openqa.selenium.WebDriver;
import org.testng.annotations.Test;
import pages.LoginPage;
import pages.ComposePage;
import utils.BrowserFactory;

public class GmailTest {

    @Test
    public void sendEmailTest() throws InterruptedException {
        WebDriver driver = BrowserFactory.startBrowser();

        LoginPage login = new LoginPage(driver);
        login.loginToGmail("yourtestemail@gmail.com", "yourpassword");

        ComposePage compose = new ComposePage(driver);
        compose.composeAndSendMail("receiver@gmail.com", "Test Mail", "This is an automated test email.");

        driver.quit();
    }
}
