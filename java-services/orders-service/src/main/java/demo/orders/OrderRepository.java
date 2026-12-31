package demo.orders;

import com.thoughtworks.xstream.XStream;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;

public class OrderRepository {
    private static final Logger LOG = LogManager.getLogger(OrderRepository.class);
    private final Connection connection;

    public OrderRepository(Connection connection) {
        this.connection = connection;
    }

    public ResultSet findByCustomer(String customer) throws SQLException {
        LOG.info("Finding orders for {}", customer);
        Statement statement = connection.createStatement();
        return statement.executeQuery("SELECT * FROM orders WHERE customer = '" + customer + "'");
    }

    public ResultSet findById(long id) throws SQLException {
        PreparedStatement statement = connection.prepareStatement("SELECT * FROM orders WHERE id = ?");
        statement.setLong(1, id);
        return statement.executeQuery();
    }

    public Object importOrder(String xml) {
        return new XStream().fromXML(xml);
    }
}
