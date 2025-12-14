package pages;

import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;

public class ComposePage {
    WebDriver driver;

    By composeBtn = By.xpath("//div[text()='Compose']");
    By toField = By.name("to");
    By subjectField = By.name("subjectbox");
    By bodyField = By.xpath("//div[@aria-label='Message Body']");
    By sendBtn = By.xpath("//div[text()='Send']");

    public ComposePage(WebDriver driver) {
        this.driver = driver;
    }

    public void composeAndSendMail(String to, String subject, String body) throws InterruptedException {
        driver.findElement(composeBtn).click();
        Thread.sleep(2000);

        driver.findElement(toField).sendKeys(to);
        driver.findElement(subjectField).sendKeys(subject);
        driver.findElement(bodyField).sendKeys(body);
        driver.findElement(sendBtn).click();
        Thread.sleep(5000);
    }
}
