# 📧 Email Templates System

A professional Python application for sending templated emails with advanced features like batch processing, variable substitution, and delivery controls.

## 🚀 Features

### Core Functionality

- **Professional Email Templates** - Pre-built templates for business, promotions, newsletters, and official correspondence
- **Dynamic Variable Substitution** - Personalize emails with custom variables `{variable_name}`
- **Multi-format Support** - Generate both HTML and plain text versions
- **Live HTML Preview** - View templates in your browser before sending

### Advanced Email Management

- **Smart Recipient Control** - Limit sending, choose first N or random selection
- **Batch Processing** - Send large volumes with configurable delays and lot sizes
- **Delivery Statistics** - Real-time counters and estimated completion times
- **Send Simulation** - Preview exactly what will be sent without actual delivery

### Professional Templates Included

- **🍪 Sales Template** - Product promotion with pricing and urgency
- **🎓 AFCI Formation** - Official training reimbursement notices
- **🎯 Generic Promotion** - Flexible discount and offer template
- **📰 Newsletter** - Multi-article news format
- **💼 Professional** - Clean corporate communication

### SMTP & Security

- **Multi-provider Support** - Gmail, Outlook, Yahoo with automatic configuration
- **Application Password Support** - Secure authentication for modern email providers
- **Connection Testing** - Verify SMTP settings before sending
- **Error Handling** - Detailed SMTP error messages and recovery suggestions

## 📋 Requirements

```
Python 3.7+
tkinter (usually included with Python)
smtplib (standard library)
ssl (standard library)
```

## 🛠️ Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/email-templates-system.git
   cd email-templates-system
   ```

2. **Run the application**
   ```bash
   python email_templates.py
   ```

## 🔧 Configuration

### Gmail Setup (Recommended)

1. Enable 2-factor authentication on your Google account
2. Generate an application password:
   - Go to [Google Account Security](https://myaccount.google.com/security)
   - Select "App passwords"
   - Choose "Mail" and generate a 16-character password
3. Use your Gmail address and the generated password in the app

### Other Email Providers

- **Outlook**: Use application password (similar process)
- **Yahoo**: Enable "Less secure app access" or use application password
- **Custom SMTP**: Configure server details manually

## 📚 Usage Guide

### Quick Start

1. Launch the application
2. Select a template from the dropdown
3. Configure your email credentials
4. Test connection
5. Add recipients and customize variables
6. Send or simulate

### Template Variables

Templates use `{variable_name}` syntax for personalization:

```
Subject: Hello {name}!
Content: Dear {name}, your order #{order_id} for {amount}€ is ready.
```

### Batch Sending

For large volumes:

1. Click "🎯 Envoi par lot"
2. Configure lot size (recommended: 25-50 emails)
3. Set delay between lots (recommended: 5-10 minutes)
4. Monitor progress with real-time updates

### Recipient Management

- **Import from file**: Supports .txt and .csv formats
- **Email validation**: Automatic detection of invalid addresses
- **Smart limits**: Prevent accidental mass sending
- **Statistical overview**: Count and preview functionality

## 📁 File Structure

```
email-templates-system/
├── email_templates.py          # Main application
├── email_config.json          # Saved configuration (auto-generated)
├── custom_templates.json      # User-created templates (auto-generated)
├── email_log.txt              # Email sending history
├── batch_email_log.txt         # Batch sending logs
└── README.md                   # This file
```

## ⚙️ Advanced Features

### Send Controls

- **Limit sending**: Set maximum number of emails per session
- **Mode selection**: All, first N, or random recipients
- **Delay configuration**: Prevent rate limiting with timed intervals
- **Real-time statistics**: Live preview of sending parameters

### Template Management

- **Custom templates**: Save your own email designs
- **Variable detection**: Automatic field generation from template content
- **HTML/Text versions**: Maintain both formats for maximum compatibility
- **Template export**: Copy HTML for use in other applications

### Logging & Analytics

- **Comprehensive logs**: Track all sending activities
- **Success/failure rates**: Monitor delivery performance
- **Batch reporting**: Detailed lot-by-lot results
- **Error categorization**: SMTP error analysis and suggestions

## ⚠️ Important Notes

### Legal Compliance

- Ensure you have permission to email all recipients
- Include unsubscribe links in marketing emails
- Respect GDPR and local privacy regulations
- Follow anti-spam laws (CAN-SPAM, etc.)

### Rate Limits

- **Gmail**: ~500 emails/day
- **Outlook**: ~300 emails/day
- **Yahoo**: ~100 emails/day

Use batch sending with appropriate delays to stay within limits.

### Best Practices

- Always test with a small group first
- Use meaningful subject lines
- Include both HTML and text versions
- Monitor bounce rates and adjust lists accordingly
- Keep templates mobile-friendly

## 🐛 Troubleshooting

### Common Issues

**"Authentication Failed"**

- Verify you're using an application password, not your regular password
- Check that 2-factor authentication is enabled
- Ensure SMTP server settings are correct

**"Connection Timeout"**

- Check your internet connection
- Verify SMTP server and port settings
- Some networks block SMTP ports - try a different network

**"Emails Going to Spam"**

- Include both HTML and text versions
- Use legitimate sender addresses
- Avoid spam trigger words in subject lines
- Consider using dedicated email services for large volumes

**Performance Issues**

- Reduce batch size for slower connections
- Increase delays between sends
- Close other network-intensive applications

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🔮 Future Enhancements

- [ ] Modern UI with CustomTkinter or PyQt6
- [ ] Database integration (SQLite)
- [ ] OAuth2 authentication for Gmail/Outlook
- [ ] Template marketplace/sharing
- [ ] Analytics dashboard with charts
- [ ] A/B testing capabilities
- [ ] API integration (SendGrid, Mailgun)
- [ ] Multi-user support with permissions
- [ ] Scheduled sending
- [ ] Contact management system

## 📞 Support

For issues, questions, or feature requests:

- Open an issue on GitHub
- Check the troubleshooting section above
- Review existing issues for similar problems

## 🙏 Acknowledgments

Built with Python's standard library and tkinter for maximum compatibility. Inspired by the need for a simple, powerful email template system for small businesses and individuals.

---

**⚠️ Disclaimer**: This software is provided as-is. Users are responsible for complying with all applicable laws and regulations regarding email marketing and data privacy. The authors are not responsible for any misuse of this software.
