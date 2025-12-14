package pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

public class LoginPage {
    WebDriver driver;

    By emailField = By.id("identifierId");
    By nextBtn = By.id("identifierNext");
    By passwordField = By.name("Passwd");
    By passNextBtn = By.id("passwordNext");

    public LoginPage(WebDriver driver) {
        this.driver = driver;
    }

    public void loginToGmail(String username, String password) throws InterruptedException {
        driver.findElement(emailField).sendKeys(username);
        driver.findElement(nextBtn).click();
        Thread.sleep(3000);

        driver.findElement(passwordField).sendKeys(password);
        driver.findElement(passNextBtn).click();
        Thread.sleep(5000);
    }
}
